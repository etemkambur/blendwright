# -*- coding: utf-8 -*-
"""Agac ve bitki agi: kaynasmis govde, yaprak kartlari, hacim normali, ruzgar rengi, LOD, FBX.

    A = agac_kur('kahraman', boy=6, tohum=2)          # [LOD0, LOD1, LOD2], her biri Ag
    o = A[0].nesne('Mese_LOD0', M)                    # M = malzemeler(doku_klasoru)
Kose rengi: R egilme (z/H)^2, G kart fazi, B titreme, A karartma (AO). UV1: atlas/kabuk. UV2: x ton farki, y tac icinde yukseklik."""
import bpy, bmesh, numpy as np, os, math
from mathutils.bvhtree import BVHTree
from mathutils import Vector
import iskelet, doku
from doku import yuva, palet, genis_uv, S
birim = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
class Ag:
    """Kose (loop) basina veri tasiyan ag biriktirici. mat: 0 kabuk, 1 atlas."""
    def __init__(s): s.V, s.F, s.N, s.U, s.U2, s.C, s.M = [], [], [], [], [], [], []; s.n = 0
    def ekle(s, V, F, N, U, C, U2=None, mat=1, loop=False):
        """loop=False: N, U, C, U2 nokta basina; True: kose basina, F sirasiyla."""
        F = [list(map(int, f)) for f in F]; i = np.concatenate([np.array(f) for f in F]); g = (lambda a: np.asarray(a, float)) if loop else (lambda a: np.asarray(a, float)[i])
        if U2 is None: U2 = np.tile([.5, .5], (len(i) if loop else len(V), 1))
        s.V.append(np.asarray(V, float)); s.F += [[k + s.n for k in f] for f in F]; s.n += len(V); s.N.append(g(N)); s.U.append(g(U)); s.U2.append(g(U2)); s.C.append(g(C)); s.M += [mat] * len(F); return s
    def ucgen(s, mat=None): return sum(len(f) - 2 for f, m in zip(s.F, s.M) if mat is None or m == mat)
    def yalniz(s, mat):
        """Yalniz bir malzemenin yuzleri (0: govde). Tohum secerken agaci iki kez kurma, bunu kullan."""
        A = Ag(); m = np.array(s.M) == mat; k = np.repeat(m, [len(f) for f in s.F]); F = [f for f, x in zip(s.F, m) if x]; i = np.unique(np.concatenate(F)); h = np.full(s.n, -1); h[i] = np.arange(len(i)); A.V = [np.vstack(s.V)[i]]; A.F = [h[f].tolist() for f in F]; A.n = len(i); A.M = [mat] * len(F)
        for ad in ('N', 'U', 'U2', 'C'): setattr(A, ad, [np.vstack(getattr(s, ad))[k]])
        return A
    def nesne(s, ad, M, bagla=True, ince=False):
        """ince: yaprak gibi tek katli ag. Onizlemede kendi golgesine dusmesin diye golgeyi arkaya kaydirilmis gorunmez kopya dusurur (yalniz Blender)."""
        me = bpy.data.meshes.new(ad); me.from_pydata(np.vstack(s.V).tolist(), [], s.F); kul = sorted(set(s.M)); [me.materials.append(M[k]) for k in kul]; me.polygons.foreach_set('material_index', [kul.index(m) for m in s.M])
        for ad_, d in (('UVMap', s.U), ('Ton', s.U2)): me.uv_layers.new(name=ad_).uv.foreach_set('vector', np.vstack(d).astype(np.float32).ravel())
        c = me.color_attributes.new(name='Ruzgar', type='FLOAT_COLOR', domain='CORNER'); c.data.foreach_set('color', np.clip(np.vstack(s.C), 0, 1).astype(np.float32).ravel()); me.uv_layers.active_index = 0; me.uv_layers[0].active_render = True
        me.update(); me.shade_smooth(); N = np.vstack(s.N).astype(float); N[np.linalg.norm(N, axis=1) < 1e-6] = (0, 0, 1); me.attributes.new('custom_normal', 'FLOAT_VECTOR', 'CORNER').data.foreach_set('vector', birim(N).astype(np.float32).ravel()); o = bpy.data.objects.new(ad, me)      # normal EN SON. normals_split_custom_set katlanmis ince dalda sifir normal birakiyor, bu yuzden dogrudan vektor (Blender 5.3'te denendi)
        if bagla: bpy.context.scene.collection.objects.link(o)
        if ince: o.visible_shadow = False
        if ince and bagla: k = o.copy(); k.name = ad + '_golge'; k.visible_shadow = True; k.visible_camera = False; k.parent = o; k.location = Vector(-GUNES * .035); bpy.context.scene.collection.objects.link(k)
        return o
# ---------------- govde ----------------
def egri(K, r, adim):
    """Catmull-Rom ile siklastir."""
    P = np.vstack([2 * K[0] - K[1], K, 2 * K[-1] - K[-2]]); R = np.r_[r[0], r, r[-1]]; O, Q = [], []
    for i in range(1, len(P) - 2):
        n = max(2, int(np.ceil(np.linalg.norm(P[i + 1] - P[i]) / adim))); t = np.linspace(0, 1, n, endpoint=False)[:, None]; f = lambda a, b, c, d: .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3); O.append(f(P[i - 1], P[i], P[i + 1], P[i + 2])); Q.append(R[i] + (R[i + 1] - R[i]) * t[:, 0] ** 1.)
    return np.vstack(O + [K[-1:]]), np.r_[np.concatenate(Q), r[-1]]
def cerceve(K):
    """Burulmayan halka ekseni (paralel tasima). Doner T, U, W, S(yol)."""
    T = birim(np.gradient(K, axis=0)); u = birim(np.cross(T[0], [1, 0, 0] if abs(T[0, 0]) < .8 else [0, 1, 0])); U = []
    for t in T: u = birim(u - t * (u @ t)); U.append(u)
    U = np.array(U); return T, U, np.cross(T, U), np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]
def boru(K, r, adim, lob=0, nl=5, burul=0):
    K, r = egri(K, r, adim * 1.6); a, b = birim(K[0] - K[1]), birim(K[-1] - K[-2]); w = np.array([.35, .65, .87]); K = np.vstack([K[0] + a * w[::-1, None] * r[0], K, K[-1] + b * w[:, None] * r[-1]]); r = np.r_[r[0] * np.sqrt(1 - w[::-1] ** 2), r, r[-1] * np.sqrt(1 - w ** 2)]      # yuvarlak uc
    T, U, W, L = cerceve(K); m = int(np.clip(2 * np.pi * r.max() / adim, 10, 64)); f = np.arange(m) * 2 * np.pi / m; s = L / L[-1]; g = nl * (f[None] - np.radians(burul) * s[:, None]); c = r[:, None] * (1 + lob * (np.cos(g) + .35 * np.cos(2 * g + 1.)))
    V = (K[:, None] + c[..., None] * (np.cos(f)[None, :, None] * U[:, None] + np.sin(f)[None, :, None] * W[:, None])).reshape(-1, 3); n = len(K); F = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)]
    V = np.vstack([V, K[0] - T[0] * r[0] * .5, K[-1] + T[-1] * r[-1] * .7]); a, b = len(V) - 2, len(V) - 1; k = (n - 1) * m; F += [(a, (j + 1) % m, j) for j in range(m)] + [(b, k + j, k + (j + 1) % m) for j in range(m)]; return V, F
def _oku(me):
    me.calc_loop_triangles(); V = np.zeros(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); F = np.zeros(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get('vertices', F); return V.reshape(-1, 3).astype(float), F.reshape(-1, 3)
def _degistir(V, F, *mod):
    me = bpy.data.meshes.new('g'); me.from_pydata(np.asarray(V).tolist(), [], [list(map(int, f)) for f in F]); o = bpy.data.objects.new('g', me); bpy.context.scene.collection.objects.link(o)
    for tip, ay in mod:
        m = o.modifiers.new('m', tip)
        for k, v in ay.items(): setattr(m, k, v)
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = bpy.data.meshes.new_from_object(e); bpy.data.objects.remove(o); r = _oku(q); bpy.data.meshes.remove(q); return r
def en_yakin(P, yollar, oncelik=0):
    """Her noktanin en yakin borusu. Doner: boru no, yuzey uzakligi, ikinci en yakin uzaklik, yol boyu, parca, oran."""
    n = len(P); D1 = np.full(n, 1e9); D2 = D1.copy(); no = np.zeros(n, int); yb = np.zeros(n); pr = np.zeros(n, int); tt = np.zeros(n)
    for b, (K, r, L) in enumerate(yollar):
        a, d = K[:-1], np.diff(K, axis=0); dd = (d ** 2).sum(1); t = np.clip(((P[:, None] - a[None]) * d[None]).sum(2) / dd, 0, 1); q = np.linalg.norm(P[:, None] - a[None] - t[..., None] * d[None], axis=2) - (r[:-1] + np.diff(r) * t); q -= np.reshape(oncelik, (-1, 1)) * (b == 0); j = q.argmin(1); i = np.arange(n); e = q[i, j]; k = e < D1; D2 = np.where(k, D1, np.minimum(D2, e)); D1 = np.where(k, e, D1); no[k] = b; pr[k] = j[k]; tt[k] = t[i, j][k]; yb[k] = (L[:-1] + np.diff(L) * t[i, j])[k] if 0 else (L[j] + (L[j + 1] - L[j]) * t[i, j])[k]
    return no, D1, D2, yb, pr, tt
class Govde:
    """Borulari kaynastirir (voxel + catalda yumusatma), istenen ucgene indirir, UV ve normali yogun formdan alir."""
    def __init__(s, T, kok, p, boy, vox=None, kabuk_boy=None):
        s.boy, s.p = boy, p; s.L = [(K * boy, r * boy, k) for K, r, k in T] + [(K * boy, r * boy, k) for K, r, k in kok]; D = s.D = p['d'] * boy; vox = vox or max(D / 26, .008); Vs, Fs, o = [], [], 0; s.kb = kabuk_boy or D * np.pi * 1.0
        for i, (K, r, k) in enumerate(s.L): V, F = boru(K, r, vox * 1.5, p['lob'] if i == 0 else p['lob'] * .5 if k == 1 else 0, 5 if i == 0 else 3, p['burul'] if i == 0 else 60); Vs.append(V); Fs += [tuple(o + a for a in f) for f in F]; o += len(V)
        V, F = _degistir(np.vstack(Vs), Fs, ('REMESH', dict(mode='VOXEL', voxel_size=vox))); s.yol = []
        for K, r, k in s.L: K, r = egri(K, r, D * .6); s.yol.append((K, r, cerceve(K)[3]))
        E = np.unique(np.sort(np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1), axis=0); no, d1, d2, *_ = en_yakin(V, s.yol); w = .25 + .75 * S(d2 - d1, D * .80, D * .10); der = np.bincount(E.ravel(), minlength=len(V))[:, None]; dip = S(d2 - d1, D * .9, D * .15) * S(V[:, 2], 1.5 * D, .7 * D)
        for i in range(90):                                                       # son 54 tur yalniz kok dibi: kok govdeye akarak girer
            g = np.zeros_like(V); np.add.at(g, E[:, 0], V[E[:, 1]]); np.add.at(g, E[:, 1], V[E[:, 0]]); V = V + (g / der - V) * (w if i < 33 else np.full(len(V), .5) if i < 36 else dip)[:, None] * .6
        s.V, s.F = V, F; n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N = np.zeros_like(V); [np.add.at(N, F[:, k], n) for k in range(3)]; s.N = birim(N); s.bvh = BVHTree.FromPolygons(V.tolist(), F.tolist()); print('  govde yogun: %d nokta, voxel %.0f mm' % (len(V), vox * 1000))
    def dusuk(s, ucgen, kademe=9, hacim=None):
        """kademe: bundan ince dallar atilir (LOD). hacim: [(merkez, yaricap)] tac, karartmaya katilir. Doner: Ag.ekle icin sozluk."""
        V, F = s.V, s.F; no, *_ = en_yakin(V, s.yol); at = np.array([k > kademe for _, _, k in s.L])
        k = ~at[no[F]].all(1) & (V[F][:, :, 2].max(1) > -.14 * s.D); F = F[k]; i = np.unique(F); h = np.full(len(V), -1); h[i] = np.arange(len(i)); V, F = _degistir(V[i], h[F], ('DECIMATE', dict(ratio=min(1, ucgen / len(F))))); F = F[np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1) > 1e-6 * s.D ** 2]; N = np.zeros_like(V)
        for a, v in enumerate(V): q, _, f, _ = s.bvh.find_nearest(v); t = s.F[f]; w = 1 / (np.linalg.norm(s.V[t] - np.array(q), axis=1) + 1e-6); N[a] = (s.N[t] * w[:, None]).sum(0)
        N = birim(N); M = V[F].mean(1); no, *_ = en_yakin(M, s.yol, s.D * (.10 + .22 * S(M[:, 2], .9 * s.D, .2 * s.D))); U = np.zeros((len(F), 3, 2))
        for b in np.unique(no):
            f = np.where(no == b)[0]; K, r, L = s.yol[b]; T, A, B, _ = cerceve(K); P = np.vstack([V[F[f]].reshape(-1, 3), M[f]]); _, _, _, yb, pr, t = en_yakin(P, [(K, r, L)]); g = lambda X: X[pr] + (X[pr + 1] - X[pr]) * t[:, None]; d = P - g(K); th = np.arctan2((d * g(B)).sum(1), (d * g(A)).sum(1)) / (2 * np.pi); n = len(f); tm = th[-n:][:, None]; tk = th[:-n].reshape(n, 3); tk = tm + (tk - tm + .5) % 1 - .5
            tek = max(1, round(2 * np.pi * np.median(r) / s.kb)); U[f, :, 0] = tk * tek + b * .37; U[f, :, 1] = yb[:-n].reshape(n, 3) * tek / (2 * np.pi * np.median(r)) / 2 + b * .61
        AO = karart(V, N, s.bvh, s.D * 2.2); z = np.clip(V[:, 2] / getattr(s, 'H', s.boy), 0, 1)
        if hacim: AO *= 1 - .35 * np.max([S(1.25 - np.linalg.norm((V - m) / r, axis=1), 0, .5) for m, r in hacim], 0)
        AO *= .55 + .45 * S(V[:, 2], -.02 * s.boy, .10 * s.boy); C = np.c_[z ** 2, z * 0, z * 0, AO]; i = F.ravel(); return dict(V=V, F=F, N=N[i], U=U.reshape(-1, 2), C=C[i], U2=np.c_[z * 0 + .5, z][i], mat=0, loop=True)
def karart(V, N, bvh, uzak, n=28):
    """Isinla ortam karartmasi, 0-1."""
    i = np.arange(n) + .5; z = i / n; a = np.pi * (1 + 5 ** .5) * i; r = np.sqrt(1 - z * z); Y = np.c_[r * np.cos(a), r * np.sin(a), z]; O = np.ones(len(V))
    for k, (v, m) in enumerate(zip(V, N)):
        x = birim(np.cross(m, [1, 0, 0] if abs(m[0]) < .8 else [0, 1, 0])); y = np.cross(m, x); p = Vector(v + m * uzak * .02); O[k] = 1 - sum((bvh.ray_cast(p, Vector(d[0] * x + d[1] * y + d[2] * m), uzak)[0] is not None) * (.4 + .6 * d[2]) for d in Y) / (.7 * n)
    return np.clip(O, 0, 1)
# ---------------- tac ----------------
def fibonacci(n): i = np.arange(n) + .5; z = 1 - 2 * i / n; a = np.pi * (1 + 5 ** .5) * i; r = np.sqrt(1 - z * z); return np.stack([r * np.cos(a), r * np.sin(a), z], 1)
def kartlar(kumeler, boy, rng, sik=1., kalkik=(18, 62), alt=-.80, rulo=42, yuvalar=('yaprak0', 'yaprak1', 'yaprak2', 'yaprak3'), H=1., pay=.70, gom=.80, bukum=.12, ort=.42):
    """Kume yuzeyine disari kabaran kartlar. Kartin dibi kumeye gomulu, ucu disari: siluette kart degil yaprak ucu gorunur. Karti ortadan bukulmus 2 dortgen (4 ucgen).
    Doner: sozluk (V n,6,3 ...); sira karisik, ilk k tanesi LOD icin yeterli dagilir."""
    tm = np.mean([m for m, r in kumeler], 0); hepsi = np.vstack([np.array([m + r, m - r]) for m, r in kumeler]); tr = np.ptp(hepsi, axis=0) / 2; tm = (hepsi.max(0) + hepsi.min(0)) / 2; O = []
    for ku, (m, r) in enumerate(kumeler):
        n = max(5, int(sik * 4 * np.pi * (np.prod(r) ** (2 / 3)) / boy ** 2)); d = birim(fibonacci(n) + rng.normal(0, .10, (n, 3))); d = d[d[:, 2] > alt]
        dz = birim(fibonacci(int(n * ort)) + rng.normal(0, .14, (int(n * ort), 3))); dz = dz[dz[:, 2] > -.95]                                  # ortu: yatik, koyu alt kat; ic hacmi gizler
        for no, x in enumerate(np.vstack([d, dz])):
            yatik = no >= len(d); p = m + x * r * (gom if not yatik else gom * .96); ic = max([0] + [1.08 - np.linalg.norm((m + x * r * .95 - m2) / r2) for j, (m2, r2) in enumerate(kumeler) if j != ku])
            if ic > .22: continue                                                         # baska kumenin icinde: gorunmez
            nn = birim(x / r); w = rng.normal(size=3) + [0, 0, .25]; tg = birim(np.cross(nn, birim(np.cross(w, nn)))); a = np.radians(rng.uniform(*kalkik) if not yatik else rng.uniform(-4, 10)); g = tg * np.cos(a) + nn * np.sin(a); kn = birim(nn - g * (nn @ g)); ro = np.radians(rng.uniform(-rulo, rulo)) * (not yatik); kn = kn * np.cos(ro) + np.cross(g, kn) * np.sin(ro); yan = np.cross(g, kn); b = boy * rng.uniform(.82, 1.18) * (1.18 if yatik else 1)
            h = b / 2; q = p - g * b * (.52 if yatik else .30); P = np.array([q - yan * h, q + yan * h, q + g * h + kn * b * bukum - yan * h, q + g * h + kn * b * bukum + yan * h, q + g * b - yan * h, q + g * b + yan * h]); O.append((P, ku, rng.random(), yuvalar[rng.integers(len(yuvalar))], rng.random() < .5, yatik))
    rng.shuffle(O); return dict(kart=O, kume=kumeler, tm=tm, tr=tr, H=H, pay=pay)
def kart_ekle(A, K, oran=1., buyut=1., sade=False):
    """oran: kartlarin kaci, buyut: kalanlar ne kadar buyur, sade: tek dortgen."""
    O = K['kart'][:max(3, int(round(len(K['kart']) * oran)))]; ton = np.random.default_rng(3).random(99)
    for P, ku, faz, yv, ay, yatik in O:
        c = (P[0] + P[1]) / 2; P = c + (P - c) * buyut - ((P[4] + P[5]) / 2 - c) * (buyut - 1) * .6; m, r = K['kume'][ku]; u0, v0, u1, v1 = yuva(yv); u0, u1 = (u1, u0) if ay else (u0, u1); U = np.array([(u0, v0), (u1, v0), (u0, (v0 + v1) / 2), (u1, (v0 + v1) / 2), (u0, v1), (u1, v1)])
        N = birim(K['pay'] * birim((P - m) / r ** 2) + (1 - K['pay']) * birim((P - K['tm']) / K['tr'] ** 2)); kn = np.array([S(np.linalg.norm((P - m2) / r2, axis=1), (.80), 1.12) for j, (m2, r2) in enumerate(K['kume']) if j != ku]); yar = kn.min(0) if len(kn) else np.ones(6)
        disa = S(np.linalg.norm((P - m) / r, axis=1), .55, 1.15); alt = S(((P - m) / r)[:, 2], -.95, .35); AO = (.44 + .56 * yar) * (.62 + .38 * disa) * (.62 + .38 * alt); AO = AO * (.80 if yatik else 1); z = np.clip(P[:, 2] / K['H'], 0, 1); C = np.c_[z ** 2, np.full(6, faz), [0, 0, .5, .5, 1, 1], AO]; U2 = np.c_[np.full(6, ton[ku % 99] * .7 + faz * .3), S(P[:, 2], K['tm'][2] - K['tr'][2], K['tm'][2] + K['tr'][2])]
        i = [0, 1, 4, 5] if sade or yatik else range(6); A.ekle(P[i], [(0, 1, 3, 2)] if sade or yatik else [(0, 1, 3, 2), (2, 3, 5, 4)], N[i], U[i], C[i], U2[i])
def ic_hacim(A, kumeler, H, renk='ic_yaprak', oran=.76, det=2, puruz=(.80, 1.14)):
    """Kartlarin arkasindaki koyu kapali kutle: taci doldurur, golgeyi o dusurur. puruz: nokta basina yaricap carpani; duz kure yerde duz daire golge birakiyordu."""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=det, radius=1); B = np.array([v.co[:] for v in bm.verts]); F = [[v.index for v in f.verts] for f in bm.faces]; bm.free()
    B0 = B
    for no, (m, r) in enumerate(kumeler):
        B = B0 * np.random.default_rng(no + 70).uniform(*puruz, (len(B0), 1))
        if renk == 'ic_yaprak': f = np.array(F).ravel(); q = B[f]; V = m + q * r * oran; z = np.clip(V[:, 2] / H, 0, 1); A.ekle(m + B * r * oran, F, birim(q / r), doku.ic_uv(len(F), no), np.c_[z ** 2, z * 0, z * 0, .50 + .30 * S(q[:, 2], -.6, .8)], np.c_[z * 0 + .5, z], loop=True); continue
        V = m + B * r * oran; z = np.clip(V[:, 2] / H, 0, 1); A.ekle(V, F, birim(B / r), palet(renk, .5 + .5 * B[:, 2]), np.c_[z ** 2, z * 0, z * 0, .45 + .25 * S(B[:, 2], -.6, .8)], np.c_[z * 0 + .5, z])
def kume_yeri(T, boy, r=(.19, .29), yassi=.82, en_az=.46, tepe=True, rng=None, kademe=(1,), kaldir=.30, topla=.18):
    """Dal uclarindan kume: her ana dalin ucuna bir kume, tepeye buyuk kume. Cok yakin olanlar birlesir. topla: kumeler govde eksenine ne kadar cekilir (0 dagilir, .3 tek kutle). r: agac boyuna gore (kucuk, buyuk)."""
    rng = rng or np.random.default_rng(1); U = [(K[-1], L) for K, _, L in T[1:] if L in kademe]; U = sorted(U, key=lambda x: -x[0][2]); O = []; mr = np.mean([k for k, _ in U], 0); U = [(k + (mr - k) * [topla, topla, topla * .5], L) for k, L in U]
    for i, (p, L) in enumerate(U):
        q = r[1] if i == 0 and tepe else rng.uniform(r[0], (r[0] + r[1]) / 2); m = p + np.array([0, 0, q * kaldir]); k = [j for j, (m2, r2) in enumerate(O) if np.linalg.norm(m - m2) < en_az * (q + r2)]
        if k: continue
        O.append((m, q))
    return [(m * boy, np.array([q, q, q * yassi]) * boy) for m, q in O]
# ---------------- malzeme (EEVEE onizleme; Unity golgelendiricisiyle ayni formul) ----------------
GUNES = np.array([-.52, -.50, .69]); GOLGE = (.40, .56, .68); GUN = (1.30, 1.22, .92); PARLAK = (1.60, 1.42, .90); SIS = (.70, .82, .90)
class Dg:
    def __init__(s, m): m.use_nodes = True; s.t = m.node_tree; s.t.nodes.clear()
    def __call__(s, tip, *g, cik=0, **ay):
        n = s.t.nodes.new(tip); [setattr(n, k, v) for k, v in ay.items()]
        for i, x in enumerate(g):
            if x is None: continue
            if isinstance(x, bpy.types.NodeSocket): s.t.links.new(x, n.inputs[i])
            else: n.inputs[i].default_value = x
        return n.outputs[cik]
    def m(s, op, *g): return s('ShaderNodeMath', *g, operation=op)
    def v(s, op, *g, cik=0): return s('ShaderNodeVectorMath', *g, operation=op, cik=cik)
    def S(s, x, a, b): return s('ShaderNodeMapRange', x, a, b, 0., 1., interpolation_type='SMOOTHSTEP')
    def lerp(s, t, a, b): n = s.t.nodes.new('ShaderNodeMix'); n.data_type = 'VECTOR'; I = [n.inputs[k] for k in (0, 4, 5)]; [s.t.links.new(x, i) if isinstance(x, bpy.types.NodeSocket) else setattr(i, 'default_value', x) for x, i in zip((t, a, b), I)]; return n.outputs[1]
def malzeme(ad, resim, normal=None, alfa=False, sis=(1e5, 2e5), arka=.0, renk=None):
    """sis: (baslangic, bitis) metre."""
    m = bpy.data.materials.new(ad); d = Dg(m); g = tuple(GUNES / np.linalg.norm(GUNES)); at = lambda n: d('ShaderNodeAttribute', attribute_name=n, cik=0); geo = m.node_tree.nodes.new('ShaderNodeNewGeometry'); lp = m.node_tree.nodes.new('ShaderNodeLightPath')
    if resim: x = m.node_tree.nodes.new('ShaderNodeTexImage'); x.image = bpy.data.images.load(resim, check_existing=True); d.t.links.new(d('ShaderNodeUVMap', uv_map='UVMap'), x.inputs[0]); R, A = x.outputs[0], x.outputs[1]
    else: R, A = renk(d), None
    N = d.v('SCALE', geo.outputs['Normal'], None, None); d.t.links.new(d.m('SUBTRACT', 1., d.m('MULTIPLY', geo.outputs['Backfacing'], 2.)), N.node.inputs[3])          # kart arkasinda cevrilen normali geri cevir: Unity'de aktarilmis normal iki yuzde ayni
    if normal: y = m.node_tree.nodes.new('ShaderNodeTexImage'); y.image = bpy.data.images.load(normal, check_existing=True); y.image.colorspace_settings.name = 'Non-Color'; d.t.links.new(d('ShaderNodeUVMap', uv_map='UVMap'), y.inputs[0]); N = d('ShaderNodeNormalMap', .8, y.outputs[0], uv_map='UVMap')
    ca = m.node_tree.nodes.new('ShaderNodeAttribute'); ca.attribute_name = 'Ruzgar'; ao = ca.outputs['Alpha']; ton = d('ShaderNodeSeparateXYZ', d('ShaderNodeUVMap', uv_map='Ton')); ty = ton.node.outputs[1]
    hl = d.m('ADD', d.m('MULTIPLY', d.v('DOT_PRODUCT', N, g, cik=1), .5), .5); sh = d('ShaderNodeSeparateColor', d('ShaderNodeShaderToRGB', d('ShaderNodeBsdfDiffuse', (1, 1, 1, 1), 0., d('ShaderNodeCombineXYZ', *g))))   # normali gunese donuk beyaz yuzey = saf golge maskesi. Normal girisine deger YAZMAK ise yaramaz, dugum baglanmali
    isik = d.m('MULTIPLY', d.S(hl, .46, .64), d.S(sh, .15, .75)); parlak = d.m('MULTIPLY', d.S(hl, .78, .95), isik); t = d.lerp(isik, GOLGE, GUN); t = d.lerp(parlak, t, PARLAK); koyu = d.lerp(d.S(ao, .15, .95), (.42, .50, .62), (1., 1., 1.)); c = d.v('MULTIPLY', d.v('MULTIPLY', R, t), koyu)
    rt = d.m('ADD', .88, d.m('MULTIPLY', ton, .24)); c = d.v('MULTIPLY', c, d('ShaderNodeCombineXYZ', d.m('ADD', .84, d.m('MULTIPLY', ton, .32)), rt, 1.))                                                                    # ton: kume sariya ya da maviye kayar
    if arka: V = d.v('SCALE', geo.outputs['Incoming'], None, None); V.node.inputs[3].default_value = -1; bt = d.m('MULTIPLY', d.m('POWER', d.m('MAXIMUM', d.v('DOT_PRODUCT', V, g, cik=1), 0.), 3.), d.m('MULTIPLY', ao, arka)); b2 = d.v('SCALE', R, None, None); d.t.links.new(bt, b2.node.inputs[3]); c = d.v('ADD', c, b2)
    cam = m.node_tree.nodes.new('ShaderNodeCameraData'); c = d.lerp(d.m('MULTIPLY', d.S(cam.outputs['View Distance'], *sis), .9), c, SIS); sh_ = d('ShaderNodeEmission', c, 1.)
    if alfa:
        ux = d('ShaderNodeSeparateXYZ', d('ShaderNodeUVMap', uv_map='UVMap')); kart = d.m('SUBTRACT', 1., d.m('MULTIPLY', d.m('GREATER_THAN', ux, .75), d.m('LESS_THAN', ux.node.outputs[1], .5))); a = d.m('MULTIPLY', d.m('GREATER_THAN', A, .5), d.m('SUBTRACT', 1., d.m('MULTIPLY', kart, lp.outputs['Is Shadow Ray'])))
        sh_ = d('ShaderNodeMixShader', a, d('ShaderNodeBsdfTransparent'), sh_); m.surface_render_method = 'DITHERED'
    d('ShaderNodeOutputMaterial', sh_) if 0 else d.t.links.new(sh_, d.t.nodes.new('ShaderNodeOutputMaterial').inputs[0]); m.use_backface_culling = False; return m
def malzemeler(k, kabuk='mese', **ay): j = lambda a: os.path.join(k, a); return {0: malzeme('Kabuk_' + kabuk, j('kabuk_%s.png' % kabuk), j('kabuk_%s_normal.png' % kabuk), **ay), 1: malzeme('Bitki_Atlas', j('bitki_atlas.png'), alfa=True, arka=.35, **ay)}
# ---------------- hazir turler ----------------
LOD_KART = ((1., 1., False), (.50, 1.32, True), (.32, 1.55, True)); LOD_GOVDE = ((1., 9, 2), (.40, 2, 1), (.10, 1, 1))
def agac_kur(tur='kahraman', boy=6., tohum=2, ucgen=1500, kart=.17, sik=2.6, kume=None, yaprak=True, kartay=None, **ayar):
    """Doner: [LOD0, LOD1, LOD2] Ag. boy: tacin tepesine kadar bitmis agac boyu, metre (kume listesi verilirse ya da yaprak=False ise olceklenmez). kume: kume_yeri ayarlari ya da hazir [(merkez, yaricap)] listesi (metre)."""
    T, kok, p = iskelet.agac(tur, tohum, **ayar); G = Govde(T, kok, p, boy); rng = np.random.default_rng(tohum + 50); ku = kume if isinstance(kume, list) else kume_yeri(T, boy, rng=rng, **(kume or {})) if yaprak else []; H = max([boy * .5] + [m[2] + r[2] for m, r in ku] + [G.V[:, 2].max()]); G.H = H; K = kartlar(ku, kart * boy, rng, sik, H=H, **(kartay or {})) if ku else None; O = []
    for (co, bu, sa), (go, kad, det) in zip(LOD_KART, LOD_GOVDE):
        A = Ag(); A.ekle(**G.dusuk(int(ucgen * go), kad, ku))
        if ku: ic_hacim(A, ku, H, det=det); kart_ekle(A, K, co, bu, sa)
        O.append(A)
    if ku and not isinstance(kume, list):
        k = boy / max(v[:, 2].max() for v in O[0].V)
        for A in O: A.V = [v * k for v in A.V]
    print('  %s: boy %.2f m, %d kume, %d kart, ucgen %s' % (tur, max(v[:, 2].max() for v in O[0].V), len(ku), len(K['kart']) if K else 0, [a.ucgen() for a in O])); return O

def cam_kur(boy=8., tohum=1, ara=.40, ucgen=700, en=.27, alt=.22, sarkma=.52, dolu=9, **ayar):
    """Igne yaprakli: duz govde, asagi dogru buyuyen etek katlari. en: en alt etek yaricapi / boy, alt: ilk katin yuksekligi, sarkma: dal ucunun dususu / yaricap, ara: iki kat arasi / o katin yaricapi (buyurse govde gorunur)."""
    T, kok, p = iskelet.agac('cam', tohum, **ayar); G = Govde(T, kok, p, boy); G.H = boy; rng = np.random.default_rng(tohum + 9); O = []; Y = T[0][0] * boy; eks = lambda z: np.array([np.interp(z, Y[:, 2], Y[:, 0]), np.interp(z, Y[:, 2], Y[:, 1]), z]); L = []; HU = []
    Z = []; z = alt
    while z < .90: Rz = en * (1 - (z - alt) / (.93 - alt)) ** .9 + .034; Z.append((z, Rz)); z += Rz * ara
    kat = len(Z)
    for i, (z, Rz) in enumerate(Z):
        f = i / (kat - 1); z = z * boy; R = boy * Rz * rng.uniform(.93, 1.07); c = eks(z); HU.append((c, R)); n = max(4, round(dolu * (1 - .55 * f))); a0 = rng.uniform(0, 6.28)
        for h, (say, rk, kal) in enumerate(((n, 1., 0.), (max(3, n - 2), .74, .20))):                      # alt halka uzun ve sarkik, ust halka kisa ve kalkik
            for k in range(say): L.append((c + [0, 0, R * .16 * h], a0 + (k + .5 * h + rng.uniform(-.16, .16)) * 2 * np.pi / say, R * rk * rng.uniform(.88, 1.12), sarkma * (1 if h == 0 else .55) + rng.uniform(-.06, .06), rng.random(), 'cam%d' % rng.integers(2), h, f))
    c = eks(.875 * boy); L += [(c, rng.uniform(0, 6.28), boy * .15, None, rng.random(), 'cam0', 0, 1.) for _ in range(3)]                       # tepe surgunu: yukari bakan kartlar
    for q, ((co, bu), (go, det)) in enumerate(zip(((1., 1.), (.55, 1.12), (.30, 1.9)), ((1., 11), (.4, 8), (.15, 6)))):
        A = Ag(); A.ekle(**G.dusuk(int(ucgen * go), 9))
        for c, R in HU:                                                                                        # ic koni
            t = np.arange(det) * 2 * np.pi / det; D = np.c_[np.cos(t), np.sin(t), t * 0]; V = np.vstack([c + [0, 0, R * .04], c + D * R * (.50 if q < 2 else .42) + [0, 0, -R * (sarkma * .31 + .22)], c + [0, 0, -R * .25]]); N = birim(np.vstack([[0, 0, 1], D + [0, 0, .5], [0, 0, -1]])); z = np.clip(V[:, 2] / boy, 0, 1); v = np.r_[.2, np.full(det, .8), 0.]
            A.ekle(V, [(0, 1 + k, 1 + (k + 1) % det) for k in range(det)] + [(det + 1, 1 + (k + 1) % det, 1 + k) for k in range(det)], N, palet('ic_cam', v), np.c_[z ** 2, z * 0, z * 0, np.r_[.5, np.full(det, .75), .3]], np.c_[z * 0 + .5, z])
        secim = [x for h in (0, 1) for x in [y for y in L if y[6] == h]] if q == 0 else [y for k, y in enumerate([y for y in L if y[6] == 0]) if q == 1 or k % 2 == 0 or y[3] is None]
        for c, a, R, sa, faz, yv, h, f in secim:
            d = np.array([np.cos(a), np.sin(a), 0]); y = np.array([-d[1], d[0], 0]); w = R * .54 * (bu if q else 1.); t = np.array([0, .5, 1.]); ust = np.array([.06, .10, 0]) * R; tepe = sa is None; sa = 0 if tepe else min(sa, (c[2] - .03 * boy - w * .34) / R); M = c + d * (t * R * (1.05 if q < 2 else 1.18))[:, None] + np.array([0, 0, 1.]) * (ust - sa * R * t ** 1.7)[:, None]; u0, v0, u1, v1 = yuva(yv)
            if tepe: M = c + d * (t * R * .10)[:, None] + np.array([0, 0, 1.]) * (t * R)[:, None]; w = R * .42
            P = np.vstack([M - y * w - [0, 0, w * .34], M, M + y * w - [0, 0, w * .34]]); U = np.array([(u, v0 + (v1 - v0) * k) for u in (u0, (u0 + u1) / 2, u1) for k in t]); r = P - c; r[:, 2] = 0; N = birim(birim(r + d * .3 * R) + [0, 0, .62]); tt = np.tile(t, 3); z = np.clip(P[:, 2] / boy, 0, 1)
            AO = (.38 + .62 * S(tt, .05, .85)) * (1. if h == 0 or f > .8 else .92); C = np.c_[z ** 2, np.full(9, faz), tt, AO]; F = [(0, 3, 4, 1), (1, 4, 5, 2), (3, 6, 7, 4), (4, 7, 8, 5)]
            if q == 2: i = [0, 2, 6, 8]; A.ekle(P[i], [(0, 2, 3, 1)], N[i], U[i], C[i], np.c_[np.full(4, faz), z[i]])
            else: A.ekle(P, F, N, U, C, np.c_[np.full(9, faz), z])
        O.append(A)
    print('  cam: %d kat, %d dal karti, ucgen %s' % (kat, len(L), [a.ucgen() for a in O])); return O

# ---------------- kucuk bitkiler: hepsi [LOD0, LOD1, LOD2], pivot kokte ----------------
def serit(P, yan, en, kat=0., yukari=None):
    """Yol boyunca serit. P n,3; en n; kat>0: ortadan V katlama (3 sutun). Doner V (sutun x n), F, sutun."""
    n = len(P); u = (birim(np.cross(np.gradient(P, axis=0), yan)) if n > 1 else np.zeros((1, 3))) if yukari is None else yukari; S_ = [-1, 1] if not kat else [-1, 0, 1]; V = np.vstack([P + yan * s * en[:, None] + u * (abs(s) * kat * en)[:, None] for s in S_]); F = [(a * n + i, (a + 1) * n + i, (a + 1) * n + i + 1, a * n + i + 1) for a in range(len(S_) - 1) for i in range(n - 1)]; return V, F, len(S_)
def _renk(z, H, faz, tit, ao, us=1.5): return np.c_[np.clip(z / H, 0, 1) ** us, np.full(len(z), faz), tit, ao]
def cimen(boy=.42, n=64, yay=.26, tohum=0, renk='cimen', en=.019, egilme=.50):
    """Opak bicak obegi (alfasiz). Distaki bicak daha yatik. Dip rengi zemine yakin olsun."""
    rng = np.random.default_rng(tohum); B = []
    for i in range(n): a = i * 2.39996 + rng.uniform(-.5, .5); q = np.sqrt((i + .5) / n); B.append((a, q * yay, boy * rng.uniform(.62, 1.15) * (1 - .25 * q), egilme * (.25 + .75 * q) * rng.uniform(.6, 1.3), rng.random(), rng.uniform(-.6, .6)))
    B = [B[i] for i in rng.permutation(n)]; O = []
    for adet, bu, m in ((n, 1., 4), (n * 55 // 100, 1.45, 3), (n * 28 // 100, 2.3, 2)):
        A = Ag()
        for a, q, h, eg, f, sap in B[:adet]:
            d = np.array([np.cos(a), np.sin(a), 0]); t = np.linspace(0, 1, m); P = d * (q + h * eg * t ** 2)[:, None] + np.array([0, 0, 1.]) * (h * (t - .28 * eg * t ** 2))[:, None]; b = a + np.pi / 2 + sap; yan = np.array([np.cos(b), np.sin(b), 0]); w = en * bu * boy / .42 * (1 - t ** 2.2) * (1 - .35 * (t == 0)); V, F, _ = serit(P[:-1], yan, w[:-1]); k = m - 1; V = np.vstack([V, P[-1:]]); F = F + [(k - 1, 2 * k - 1, 2 * k)]; t = np.r_[t[:-1], t[:-1], 1.]
            A.ekle(V, F, birim(np.array([0, 0, 1.]) + .45 * d * np.r_[np.full(2 * k + 1, 1.)][:, None]), palet(renk, .04 + .92 * t), _renk(V[:, 2], boy, f, t * .5, .62 + .38 * S(t, 0, .6)), np.c_[np.full(len(t), f), t])
        O.append(A)
    return O
def cali(boy=1., tohum=0, yan=4, sik=2.3, kart=.46, meyve=0, meyve_renk='kirmizi', yuvalar=('yaprak0', 'yaprak1', 'yaprak2', 'yaprak3')):
    """Bir buyuk + kucuk yumrular, dibi zemine oturur. meyve: kirmizi top sayisi."""
    rng = np.random.default_rng(tohum); ku = [(np.array([0, 0, boy * .46]), np.array([.50, .46, .44]) * boy)]; a0 = rng.uniform(0, 6.28)
    for i in range(yan): a = a0 + i * 2 * np.pi / yan + rng.uniform(-.4, .4); r = boy * rng.uniform(.24, .34); ku.append((np.array([np.cos(a) * boy * .52, np.sin(a) * boy * .50, r * .80]), np.array([r, r, r * .88])))
    K = kartlar(ku, kart * boy, rng, sik, H=boy, alt=-.62, yuvalar=yuvalar, ort=.6); K['kart'] = [x for x in K['kart'] if x[0][:, 2].max() > .03 * boy]; dis = [x for x in K['kart'] if not x[5] and x[0][2:4, 2].mean() > .18 * boy]; O = []; Y = [(k, *x) for k in range(1) for x in [(birim(v) * [1, 1, .9]) for v in fibonacci(max(1, meyve) * 2) if v[2] > -.1]]
    for (co, bu, sa), det in zip(((1., 1., False), (.5, 1.35, True), (.24, 1.85, True)), (2, 1, 1)):
        A = Ag(); ic_hacim(A, ku, boy, oran=.66, det=det); kart_ekle(A, K, co, bu, sa)
        if meyve and det == 2:
            bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); B = np.array([v.co[:] for v in bm.verts]); F = [[v.index for v in f.verts] for f in bm.faces]; bm.free()
            for _ in range(meyve):                                       # meyve kartin sapinda durur, havada kalmaz
                x = dis[rng.integers(len(dis))]; m, r = ku[x[1]]; q = x[0][2:4].mean(0); d = birim((q - m) / r); V = q + d * boy * .03 + B * boy * .042
                A.ekle(V, F, birim(B + d * .6), palet(meyve_renk, .5 + .5 * B[:, 2]), _renk(V[:, 2], boy, .5, V[:, 0] * 0, V[:, 0] * 0 + .95, 2))
        for v in A.V: v[:, 2] = np.maximum(v[:, 2], -.06 * boy)                      # topragin altinda kalan kisim sinir kutusunu sisirmesin
        O.append(A)
    return O
def _yaprak(A, kok, az, L, en, kalk, dus, renk, faz, H, m=5, sap=.0, kat=.30, uc=.75):
    """Gercek ag yaprak: kokten yaylanip duser, ortadan katli. renk None: atlastaki genis yaprak resmi."""
    d = np.array([np.cos(az), np.sin(az), 0]); t = np.r_[np.linspace(0, .86, m - 1), 1.] if m > 3 else np.linspace(0, 1, m); P = kok + d * (L * (t * np.cos(kalk) + .12 * t * t))[:, None] + np.array([0, 0, 1.]) * (L * (t * np.sin(kalk) - dus * t ** 2.2))[:, None]; P[1:, 2] = np.maximum(P[1:, 2], H * .03); s = np.clip((t - sap) / (1 - sap), 0, 1); w = en / 2 * np.maximum(np.sin(np.pi * s ** uc), 0) ** .8 + en * .035; w[-1] = en * .02; y = np.array([-d[1], d[0], 0]); V, F, _ = serit(P, y, w, kat); c = np.repeat([0, 1, 0], m); tt = np.tile(t, 3); n = birim(np.cross(np.gradient(P, axis=0), y)); n *= np.sign(n[:, 2:3] + 1e-6); N = birim(np.tile(n, (3, 1)) + y * np.repeat([-.45, 0, .45], m)[:, None] + [0, 0, .35])
    A.ekle(V, F, N, palet(renk, np.clip(.16 + .50 * tt + .30 * c, 0, 1)) if renk else genis_uv(np.tile(s, 3), np.repeat([0, .5, 1.], m)), _renk(V[:, 2], H, faz, tt * .6, .45 + .55 * S(tt, .05, .5)), np.c_[np.full(3 * m, faz), tt])
def genis_yaprak(boy=.5, n=17, tohum=0, renk=None):
    """Iri yaprakli zemin bitkisi (hosta gibi). Ic yaprak dik, dis yaprak yatik."""
    rng = np.random.default_rng(tohum); B = [(i * 2.39996 + rng.uniform(-.3, .3), (i + .5) / n, rng.uniform(.85, 1.15), rng.random()) for i in range(n)]; O = []
    for adet, bu, m in ((n, 1., 6), (n * 7 // 10, 1.15, 4), (n * 45 // 100, 1.45, 3)):
        A = Ag()
        for i, (a, f, u, faz) in enumerate(B):
            if i * adet // n == (i - 1) * adet // n and i: continue
            _yaprak(A, np.array([np.cos(a), np.sin(a), 0]) * boy * .05, a, boy * (.82 + .30 * f) * u, boy * .40 * bu * u, np.radians(80 - 46 * f), .22 + .36 * f, renk, faz, boy, m, .28, .34, .82)
        O.append(A)
    return O
def egrelti(boy=.75, n=13, tohum=0):
    """Atlas karti serit: ortadan katli, yay cizip duser."""
    rng = np.random.default_rng(tohum); B = [(i * 2.39996 + rng.uniform(-.25, .25), (i + .5) / n, rng.uniform(.85, 1.12), rng.random()) for i in range(n)]; O = []; u0, v0, u1, v1 = yuva('egrelti')
    for adet, bu, m, kat in ((n, 1., 6, .38), (max(5, n * 7 // 10), 1.12, 4, .38), (max(4, n * 45 // 100), 1.3, 3, 0)):
        A = Ag()
        for i, (a, f, u, faz) in enumerate(B):
            if i * adet // n == (i - 1) * adet // n and i: continue
            L = boy * 1.16 * u * (.78 + .22 * f); k = np.radians(80 - 34 * f); d = np.array([np.cos(a), np.sin(a), 0]); t = np.linspace(0, 1, m); y = np.array([-d[1], d[0], 0]); P = d * (L * (t * np.cos(k) + .30 * t * t))[:, None] + np.array([0, 0, 1.]) * (L * (t * np.sin(k) - (.26 + .30 * f) * t ** 2.2))[:, None]; P[1:, 2] = np.maximum(P[1:, 2], boy * .05); yl = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = yl / yl[-1]; V, F, sn = serit(P, y, np.full(m, L * .20 * bu), kat); c = np.linspace(0, 1, sn); n_ = birim(np.cross(np.gradient(P, axis=0), y)); n_ *= np.sign(n_[:, 2:3] + 1e-6); tt = np.tile(t, sn)
            A.ekle(V, F, birim(np.tile(n_, (sn, 1)) + y * np.repeat((c - .5) * .9, m)[:, None] + [0, 0, .5]), np.c_[u0 + (u1 - u0) * np.repeat(c, m), v0 + (v1 - v0) * tt], _renk(V[:, 2], boy, faz, tt * .7, .45 + .55 * S(tt, 0, .5)), np.c_[np.full(len(V), faz), tt])
        O.append(A)
    return O
CICEK = {'papatya': dict(yap=9, renk='beyaz', gobek=.30, canak=.16, en=.27, bas=.17), 'lale': dict(yap=6, renk='pembe', gobek=0, canak=1.25, en=.78, bas=.13), 'sari': dict(yap=6, renk='sari', gobek=.26, canak=.42, en=.66, bas=.13), 'basak': dict(yap=5, renk='mor', gobek=0, canak=.75, en=.62, bas=.058, kule=10)}
def cicek(tur='papatya', boy=.45, sap=4, tohum=0):
    """Birkac sapli obek. kule: ust uste kucuk cicek (aci bakla / lavanta)."""
    p = CICEK[tur]; rng = np.random.default_rng(tohum); B = []
    for i in range(sap): a = i * 2.39996 + rng.uniform(-.5, .5); B.append((a, boy * .07 * np.sqrt(i), boy * rng.uniform(.70, 1.02), rng.uniform(.06, .22), rng.random(), rng.uniform(.85, 1.15)))
    def bas(A, c, eks, R, faz, m, can, yap, top=True, don=0.):
        x = birim(np.cross(eks, [1, 0, 0.1])); y = np.cross(eks, x)
        for k in range(yap):
            w = don + k * 2 * np.pi / yap; d = np.cos(w) * x + np.sin(w) * y; yan = -np.sin(w) * x + np.cos(w) * y; t = np.linspace(0, 1, m); acik = can * (1 - .55 * t) if can > .8 else can * t; P = c + d * (R * (.10 + t * np.cos(can * (.75 if can > .8 else .6)) * (1 if can < .8 else .75 * (1 - .25 * t ** 3))))[:, None] + eks * (R * (np.sin(can) * t ** (1.2 if can < .8 else .9) * (1 if can < .8 else 1.5) - .10 * t * (can < .3)))[:, None]; e = R * p['en'] * (np.array([.30, 1., .62]) if m == 3 else np.array([.45, .9])); V, F, _ = serit(P, yan, e); tt = np.tile(t, 2); z = V[:, 2]
            A.ekle(V, F, birim(eks * .9 + d * .5 + [0, 0, .5] + 0 * V), palet(p['renk'], .15 + .85 * tt), _renk(z, boy, faz, z * 0 + .3, .72 + .28 * tt), np.c_[z * 0 + .5, tt])
        if p['gobek'] and top:
            g = p['gobek'] * R; q = np.arange(6) * np.pi / 3; H_ = [c + eks * g * .15 + g * (np.cos(k) * x + np.sin(k) * y) for k in q]; I = [c + eks * g * .62 + g * .6 * (np.cos(k + .5) * x + np.sin(k + .5) * y) for k in q]; V = np.array(H_ + I + [c + eks * g * .8]); F = [(k, (k + 1) % 6, 6 + (k + 1) % 6, 6 + k) for k in range(6)] + [(6 + k, 6 + (k + 1) % 6, 12) for k in range(6)]; A.ekle(V, F, birim(V - c + eks * g * .3), palet('gobek', np.r_[np.full(6, .1), np.full(6, .6), 1.]), _renk(V[:, 2], boy, faz, V[:, 2] * 0 + .3, V[:, 2] * 0 + .95))
    O = []
    for adet, m, det, bu in ((sap, 3, 4, 1.), (max(1, sap * 7 // 10), 2, 3, 1.15), (max(1, sap // 2), 2, 0, 1.35)):
        A = Ag()
        for a, q, h, eg, faz, u in B[:adet]:
            d = np.array([np.cos(a), np.sin(a), 0]); t = np.linspace(0, 1, det or 3); P = d * (q + h * eg * t ** 2)[:, None] + np.array([0, 0, 1.]) * (h * t)[:, None]; r = boy * (.014 if det else .022) * (1.25 - .4 * t)
            for k in range(3 if det else 2): w = k * 2 * np.pi / 3 + a; w2 = w + 2 * np.pi / 3; V = np.vstack([P + r[:, None] * np.array([np.cos(w), np.sin(w), 0]), P + r[:, None] * np.array([np.cos(w2), np.sin(w2), 0])]); n = len(t); dn = np.array([np.cos(w + 1.05), np.sin(w + 1.05), .4]); A.ekle(V, [(i, n + i, n + i + 1, i + 1) for i in range(n - 1)], birim(np.tile(dn, (2 * n, 1))), palet('sap', np.tile(t, 2)), _renk(V[:, 2], boy, faz, V[:, 2] * 0, .55 + .45 * np.tile(t, 2)))
            eks = birim(P[-1] - P[-2] + d * boy * .10)
            if p.get('kule'):
                kn = p['kule'] if det == 4 else p['kule'] * 2 // 3 if det else 4
                for j in range(kn): f = j / (kn - 1); bas(A, P[-1] - (P[-1] - P[-2]) * 0 + np.array([0, 0, 1.]) * h * (.0 + .46 * f) + d * h * .05 * f - [0, 0, h * .14], birim(eks + [0, 0, .4]), boy * p['bas'] * bu * (1.55 - 1.1 * f) * u, faz, 2, p['canak'] * (1 - .5 * f), p['yap'] if det else 4, True, j * .63)
            else: bas(A, P[-1], eks, boy * p['bas'] * bu * u * 1.25, faz, m, p['canak'], p['yap'] if det else max(4, p['yap'] * 2 // 3), det > 0)
            if det:
                for j in range(2 if det == 4 else 1): _yaprak(A, d * q, a + 1.4 + j * 2.8, h * .62, boy * .10, np.radians(58), .30, 'sap', faz, boy, 4, .05, .25)
        O.append(A)
    return O

# ---------------- FBX ve ruzgar denetimi ----------------
def fbx(klasor, ad, lodlar, M):
    """Tek FBX, <ad>_LOD0/1/2; Unity LODGroup'u addan kurar. Eksen: Blender (x,y,z) -> Unity (-x,z,-y); Unity'de bakeAxisConversion KAPALI."""
    for i in range(len(lodlar)):                                  # ad doluysa Blender .001 ekler, Unity LODGroup kurmaz
        n = '%s_LOD%d' % (ad, i); me = bpy.data.meshes.get(n)
        if me and not me.users: bpy.data.meshes.remove(me); me = None
        if me or n in bpy.data.objects: raise ValueError('sahnede zaten %s var: once onu sil ya da adini degistir' % n)
    os.makedirs(klasor, exist_ok=True); bpy.ops.object.select_all(action='DESELECT'); O = [a.nesne('%s_LOD%d' % (ad, i), M) for i, a in enumerate(lodlar)]; [o.select_set(True) for o in O]; yol = os.path.join(klasor, ad + '.fbx')
    bpy.ops.export_scene.fbx(filepath=yol, use_selection=True, object_types={'MESH'}, apply_scale_options='FBX_SCALE_UNITS', axis_forward='-Z', axis_up='Y', bake_space_transform=True, use_mesh_modifiers=False, mesh_smooth_type='OFF', use_triangles=True, colors_type='LINEAR', prioritize_active_color=True, bake_anim=False, add_leaf_bones=False)
    print('fbx %s %d KB, ucgen %s' % (yol, os.path.getsize(yol) // 1024, [a.ucgen() for a in lodlar])); return O, yol
def fbx_oku(yol):
    """FBX dosyasindaki sayilari dogrudan okur (Blender'a geri almak yaniltir: ice aktarici kose rengini sRGB sayar). Doner {ag adi: (yer, normal, renk, uv sayisi)}, kose basina, Blender ekseninde."""
    from io_scene_fbx import parse_fbx
    al = lambda e, *yol_: e if not yol_ else al(next(x for x in e.elems if x.id == yol_[0]), *yol_[1:]); kok, _ = parse_fbx.parse(yol); D = {}; ek = lambda a: np.c_[a[:, 0], -a[:, 2], a[:, 1]]
    def katman(g, ad, deger, idx, n, k):
        e = al(g, ad); v = np.array(al(e, deger).props[0], float).reshape(-1, n); i = [x for x in e.elems if x.id == idx]; v = v[np.array(i[0].props[0])] if i else v; return v[k] if al(e, b'MappingInformationType').props[0] != b'ByPolygonVertex' else v
    for g in al(kok, b'Objects').elems:
        if g.id != b'Geometry': continue
        k = np.array(al(g, b'PolygonVertexIndex').props[0]); k = np.where(k < 0, -k - 1, k); V = np.array(al(g, b'Vertices').props[0], float).reshape(-1, 3)
        D[g.props[1].split(b'\0')[0].decode().split('.')[0]] = ek(V)[k], ek(katman(g, b'LayerElementNormal', b'Normals', b'NormalsIndex', 3, k)), katman(g, b'LayerElementColor', b'Colors', b'ColorIndex', 4, k), sum(x.id == b'LayerElementUV' for x in g.elems)
    return D
def fbx_denetle(O, yol):
    """Dosyadaki yer, normal, kose rengi ve UV sayisini sahnedeki agla karsilastirir. Doner sorun listesi."""
    from mathutils.kdtree import KDTree
    D = fbx_oku(yol); sor = []; r = np.random.default_rng(0)
    for o in O:
        me = o.data; k = D.get(o.name.split('.')[0])
        if k is None: sor.append(o.name + ' yok'); continue
        n = len(me.loops); vi = np.zeros(n, int); me.loops.foreach_get('vertex_index', vi); V = np.array([v.co[:] for v in me.vertices])[vi]; N = np.array([c.vector[:] for c in me.corner_normals]); C = np.zeros(n * 4, np.float32); me.color_attributes[0].data.foreach_get('color', C); C = C.reshape(-1, 4)
        P, NK, CK, uv = k; ol = max(1e-9, np.ptp(P, axis=0).max()) / np.ptp(V, axis=0).max(); P = P / ol; kd = KDTree(len(P)); [kd.insert(x, i) for i, x in enumerate(P)]; kd.balance(); e = []
        for i in r.choice(n, min(1500, n), replace=False):
            j = np.array([q[1] for q in kd.find_range(V[i], 1e-4)], int)
            if not len(j): e.append((9, 180, 9)); continue
            a = np.degrees(np.arccos(np.clip(NK[j] @ N[i], -1, 1))); c = np.abs(CK[j] - C[i]).max(1); q = np.argmin(a / 90 + c); e.append((np.linalg.norm(P[j[q]] - V[i]), a[q], c[q]))
        e = np.max(e, axis=0); print('  %s: yer %.5f m, normal %.2f derece, renk %.4f, UV katmani %d, olcek %.3g, taban z %.3f' % (o.name, *e, uv, ol, V[:, 2].min()))
        if e[0] > 1e-3 or e[1] > 1.5 or e[2] > .01 or uv != 2: sor.append(o.name)
    print('   ' + ('FBX SORUN YOK' if not sor else 'FBX SORUN: %s' % sor)); return sor
def ruzgar(V, C, zaman, yer=(0, 0, 0), yon=(1, .3, 0), hiz=.2, genlik=.2, gecikme=.15, ornek_faz=.5, kart_faz=0., esinti=.05, titreme=.015):
    """Unity golgelendiricisindeki formulun aynisi (Blender ekseninde). V n,3; C n,4."""
    fr = lambda x: x - np.floor(x); t = 2 * np.pi; yer = np.array(yer, float); ornek = fr(np.sin(yer @ [12.9898, 37.719, 78.233]) * 43758.5453); y = np.array([yon[0], yon[1], 0.]); y /= np.linalg.norm(y); yol = yer @ y * esinti - zaman * hiz * .35; es = .5 + .3 * np.sin(t * yol) + .2 * np.sin(t * yol * 2.3 + 1.7)
    faz = zaman * hiz - C[:, 0] * gecikme + ornek * ornek_faz + C[:, 1] * kart_faz; ana = (.6 + .4 * np.sin(t * faz)) * es * genlik * C[:, 0]; ti = np.sin(t * (zaman * hiz * 6 + C[:, 1] * 7 + ornek)) * titreme * C[:, 2] * es; Q = V + ana[:, None] * y + ti[:, None] * [0, 0, 1]; return birim(Q) * np.linalg.norm(V, axis=1, keepdims=True)
