# -*- coding: utf-8 -*-
"""Yuz: bitmis (rig'li, bake'li) hayvana cene ve goz kapagi ekler. Var olan noktalar kipirdamaz; yuz kemikleri durustayken eski hareketler aynen kalir.

    f = Agiz([on orta, ..., kose])                         # agiz cizgisi, m, +X yarisi (tur dosyasindaki AGIZ)
    Y = yarik_ac(o, f, ...)                                # deri cizgi boyunca kesilir, dudak iki kat olur, icine koyu kapali cep
    kapak_ekle(o, goz, 'ust' / 'alt', ...)                 # kureden biraz buyuk kapali dilim: durusta derinin altinda sakli, donunce gozu orter
    kemik_ekle(arm, K); cene_agirlik(o, arm, f, ...)       # Head'in payindan ayrilir, toplam degismez
Neden ayri kapak: goz deliginin kenarini asagi cekmek kas ile kenar arasindaki tek sira yuzu 5 kat gerer ve kureye gomer. Dilim kureyle ayni merkezde doner, hicbir acida kureye girmez."""
import bpy, bmesh, numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from rig import V3, bir, sm, oku, yaz, nokta, komsu, sinirla, al, sifirla
AY = V3(-1, 1, 1)
class Agiz:
    """Agiz cizgisi. f(P) -> (cizgiden yukseklik, cizgi boyunca yer 0 = on orta, 1 = kose, ustten uzaklik)"""
    def __init__(s, Q): s.Q = np.asarray(Q, float); q = s.Q[:, :2]; L = np.linalg.norm(np.diff(q, axis=0), axis=1); s.t = np.insert(np.cumsum(L), 0, 0); s.boy = s.t[-1]; s.kose = s.Q[-1]
    def __call__(s, P):
        P = np.atleast_2d(np.asarray(P, float)); p = np.c_[np.abs(P[:, 0]), P[:, 1]]; q = s.Q[:, :2]; en = np.full(len(p), 9e9); T = np.zeros(len(p)); Z = np.zeros(len(p)); n = len(q) - 1
        for i in range(n):
            d = q[i + 1] - q[i]; L = np.linalg.norm(d); u = (p - q[i]) @ d / L ** 2; u = np.clip(u, 0 if i else -9, 1 if i < n - 1 else 9); m = np.linalg.norm(p - q[i] - u[:, None] * d, axis=1); g = m < en; en[g] = m[g]; T[g] = (s.t[i] + u * L)[g]; Z[g] = (s.Q[i, 2] + np.clip(u, 0, 1) * (s.Q[i + 1, 2] - s.Q[i, 2]))[g]
        return P[:, 2] - Z, T / s.boy, en

# ---- dokuda bos yer
def bos_yer(o, boy, n, pay=10):
    """Dokuda hicbir UV adasina degmeyen n x n piksellik kare: (x, y) piksel."""
    from pisir import uv_maske
    d = sum(uv_maske(x, boy).astype(np.int32) for x in (o if isinstance(o, (list, tuple)) else [o])).clip(0, 1); S = np.pad(d.cumsum(0).cumsum(1), ((1, 0), (1, 0))); m = n + 2 * pay; T = S[m:, m:] - S[:-m, m:] - S[m:, :-m] + S[:-m, :-m]; y, x = np.nonzero(T == 0); assert len(y), 'dokuda %d piksellik bos kare yok' % m
    k = int(np.argmin(x + y)); return int(x[k] + pay), int(y[k] + pay)
def oku_im(yol, veri=False):
    """veri: normal ve AO. 16 bit resim renk diye okunursa Blender degerleri dogrusala cevirir, normal haritasi bozulur."""
    im = bpy.data.images.load(yol, check_existing=False); im.colorspace_settings.name = 'Non-Color' if veri else im.colorspace_settings.name; a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); a = a.reshape(im.size[1], im.size[0], -1); bpy.data.images.remove(im); return a
def yaz_im(yol, a, bit='8', veri=False):
    from pisir import yaz
    im = bpy.data.images.new('_y', a.shape[1], a.shape[0], float_buffer=bit == '16'); im.colorspace_settings.name = 'Non-Color' if veri else im.colorspace_settings.name; im.pixels.foreach_set(a.astype(np.float32).ravel())
    if bit == '16': yaz(im, yol, '16')
    else: im.filepath_raw = yol; im.file_format = 'PNG'; im.save()
    bpy.data.images.remove(im)

# ---- agiz yarigi
def cene_dolgu(P, f, ek, r, bit=(.55, 1.15)):
    """Ince alt ceneye et: agiz cizgisinin altindaki noktalarin asagi kaymasi (m). ek: en cok kayma, r: cizginin bu kadar altinda tam kayma (cizgi yerinde kalir, agiz kapanir). bit: cizgi boyunca sonme araligi (1 = kose). yarik_ac'tan ONCE uygulanir; cep de kendiliginden derinlesir."""
    h, t, _ = f(P); return ek * (.45 + .55 * sm(t / .32)) * sm(-h / r) * (1 - sm((t - bit[0]) / (bit[1] - bit[0])))      # uca dogru azalir: cene ucu sivri kalir, kirisik yapmaz
def yarik_ac(o, f, kare, ic=.36, dil=True, yuk=(.010, .012), derin=.02, kap=.03):
    """Deriyi agiz cizgisi boyunca keser, ust ve alt dudagi ayirir, arasini kapali koyu ceple doldurur. o: UCGENLENMIS ag. kare: (u0, v0, en) dokudaki bos karenin UV'si; cep u boyunca 0 dudak .. .5 dip, dil .5-1.
    ic: dudaktan ice kayma (0-1, orta cizgiye). yuk: damagin yukselmesi, tabanin alcalmasi (m). derin: bogazin koseden geriye payi. kap: cizgiden bu kadar uzak (m) yuz kesilmez.
    Yeni noktalar 'yuz' tam sayi niteliginde: 1 ust dudak, 2 alt dudak, 3 damak, 4 taban, 5 kose, 6 dil."""
    bm = bmesh.new(); bm.from_mesh(o.data); uv = bm.loops.layers.uv.active; yk = bm.verts.layers.int.get('yuz') or bm.verts.layers.int.new('yuz'); dv = bm.verts.layers.deform.active; bm.verts.ensure_lookup_table()
    P = np.array([v.co[:] for v in bm.verts]); h, t, u = f(P); bol = (np.abs(h) < kap) & (t < 1.25) & (u < kap); B = {bm.verts[i] for i in np.flatnonzero(bol)}; H = {v: float(h[v.index]) for v in bm.verts}; cz = set()
    for e in list(bm.edges):                                                        # cizginin dibinden gecen nokta: kesmeden cizgiye say
        a, b = e.verts
        if a in B and b in B and H[a] * H[b] < 0:
            k = H[a] / (H[a] - H[b])
            if k < .07: H[a] = 0.; cz.add(a)
            elif k > .93: H[b] = 0.; cz.add(b)
    for e in list(bm.edges):
        a, b = e.verts
        if (a in B or b in B) and H[a] * H[b] < 0:
            k = H[a] / (H[a] - H[b]); _, v = bmesh.utils.edge_split(e, a, k); H[v] = 0.; cz.add(v)
    for g in list(bm.faces):
        c = [v for v in g.verts if v in cz]
        for i in range(len(c)):
            for j in range(i + 1, len(c)):
                if g.is_valid and c[i] in g.verts and c[j] in g.verts and not bm.edges.get((c[i], c[j])):
                    try: bmesh.utils.face_split(g, c[i], c[j])
                    except ValueError: pass
    bm.normal_update(); L = list(cz); _, t, _ = f([v.co[:] for v in L]); T = dict(zip(L, t)); kom = {v: [e.other_vert(v) for e in v.link_edges if e.other_vert(v) in cz] for v in L}
    # yol: on ortadan iki yana, koseye kadar
    s0 = min(L, key=lambda v: abs(v.co.x) + 9 * (T[v] > .3)); yol = [s0]
    for yan in (1, -1):
        v, onc = s0, None
        while True:
            A = [w for w in kom[v] if w not in yol and T[w] > T[v] - .02 and (w.co.x * yan > -1e-6) and T[w] <= 1.06]
            if not A: break
            w = max(A, key=lambda w: (w.co.x * yan > 1e-6, -abs(w.co.z - v.co.z))); yol = yol + [w] if yan > 0 else [w] + yol; v = w
    en_ = [bm.edges.get((a, b)) for a, b in zip(yol, yol[1:])]; assert all(en_) and len(yol) > 6, 'agiz yolu kopuk'; n = len(yol); pt = [v.co.copy() for v in yol]
    k0 = {tuple(np.round(p, 7)) for p in pt}; bmesh.ops.split_edges(bm, edges=en_); bm.verts.ensure_lookup_table(); bm.normal_update(); U, D = [None] * n, [None] * n; ye = {tuple(np.round(p, 7)): i for i, p in enumerate(pt)}
    for v in bm.verts:
        i = ye.get(tuple(np.round(v.co, 7)))
        if i is None or not v.link_faces: continue
        if i in (0, n - 1): U[i] = D[i] = v; v[yk] = 5; continue
        s = sum(f(x.calc_center_median()[:])[0][0] for x in v.link_faces)
        if s > 0: U[i] = v; v[yk] = 1
        else: D[i] = v; v[yk] = 2
    assert all(U) and all(D) and all(U[i] is not D[i] for i in range(1, n - 1)), 'dudak ayrilmadi'
    # cep: her noktada derinin kalinligi olculur, taban ve damak onun yarisini gecmez (ince alt cenede disari cikmasin)
    BV = BVHTree.FromBMesh(bm); ky = max(p.y for p in pt) + derin; X = np.array([p[:] for p in pt]); on_y = X[:, 1].min(); C = np.c_[np.zeros(n), np.clip(X[:, 1] + .5 * np.abs(X[:, 0]), on_y + .35 * (ky - on_y), ky), X[:, 2]]
    Q, du, dd = np.empty((n, 3)), np.empty(n), np.empty(n)
    for i in range(n):
        for a in (ic, ic * .75, ic * .5, ic * .25):
            q = X[i] + a * (C[i] - X[i]); q[1] += derin * (i in (0, n - 1)); H_ = [BV.ray_cast(Vector(q), Vector((0, 0, z))) for z in (1, -1)]
            if all(h_[0] is not None and h_[1].z * z > 0 and h_[3] > .35 * m_ for h_, z, m_ in zip(H_, (1, -1), yuk)): break
        Q[i] = q; du[i], dd[i] = [min(m_, .5 * h_[3]) if h_[0] is not None else .1 * m_ for h_, m_ in zip(H_, yuk)]
    for _ in range(3): du, dd = [np.minimum(v, np.convolve(np.r_[v[0], v, v[-1]], (.25, .5, .25), 'valid')) for v in (du, dd)]; Q[1:-1] = .5 * Q[1:-1] + .25 * (Q[2:] + Q[:-2])
    def sira(d, no):
        R = []
        for i in range(n):
            q = Q[i].copy(); q[2] += d[i] * (.45 if i in (0, n - 1) else 1); v = bm.verts.new(q); v[yk] = no; R.append(v)
            if dv:
                for g, w in (U[i] if no == 3 else D[i])[dv].items(): v[dv][g] = w
        return R
    PU, PD = sira(du, 3), sira(-dd, 4); u0, v0, w_ = kare; yeni = []
    def yuz(vs, us):
        vs, us = vs[::-1], us[::-1]; g = bm.faces.new(vs); g.smooth = True; yeni.append(g)
        for l, a in zip(g.loops, us): l[uv].uv = (u0 + w_ * a[0], v0 + w_ * a[1])
        return g
    for i in range(n - 1):                                                          # u: 0 dudak -> .45 dip; v: cizgi boyunca
        a, b = i / (n - 1), (i + 1) / (n - 1)
        yuz([U[i], PU[i], PU[i + 1], U[i + 1]], [(.03, a), (.22, a), (.22, b), (.03, b)]); yuz([D[i + 1], PD[i + 1], PD[i], D[i]], [(.03, b), (.22, b), (.22, a), (.03, a)])
    for i, ters in ((0, 1), (n - 1, 0)): q = [U[i], PD[i], PU[i]]; yuz(q[::-1] if ters else q, [(.05, .5), (.4, .4), (.4, .6)])
    yuz(PU, [(.36, .1 + .8 * i / (n - 1)) for i in range(n)]); yuz(PD[::-1], [(.36, .1 + .8 * i / (n - 1)) for i in range(n)]); yuz([PU[0], PD[0], PD[-1], PU[-1]], [(.45, .2), (.45, .4), (.45, .6), (.45, .8)])
    bmesh.ops.recalc_face_normals(bm, faces=yeni); du_ = [e for e in bm.edges if len(e.link_faces) == 2 and sum(g in ye_ for g in e.link_faces) == 1] if (ye_ := set(yeni)) else []
    if sum(not e.is_contiguous for e in du_) > len(du_) / 2: bmesh.ops.reverse_faces(bm, faces=yeni)                                     # cep, dudaktaki deriyle ayni yone baksin (tek yuzlu cizimde kaybolmasin)
    bmesh.ops.triangulate(bm, faces=[g for g in bm.faces if len(g.verts) > 3]); bm.normal_update()
    # cep yonu: boslugun icine baksin (damak asagi, taban yukari)
    c = [g for g in bm.faces if all(v[yk] == 3 for v in g.verts)]; print('agiz: yol %d nokta, damak normali z %.2f' % (n, np.mean([g.normal.z for g in c])))
    ek = 0
    if dil:                                                                         # dil: tabana yatik kapali yaprak
        pd = np.array(sorted((v.co.y, abs(v.co.x), v.co.z, d_) for v, d_ in zip(PD[1:-1], dd[1:-1]))); ar = pd[-1, 0] - pd[0, 0]; y0, y1 = pd[-1, 0] - .04 * ar, pd[0, 0] + .16 * ar; G = []; m = 8; nd = 12; al_ = lambda y, k: np.interp(y, pd[:, 0], np.convolve(np.r_[[pd[0, k]] * 2, pd[:, k], [pd[-1, k]] * 2], np.ones(5) / 5, 'valid'))
        for a in range(m + 1):
            s_ = a / m; y = y0 + (y1 - y0) * s_; g_ = al_(y, 1) * .78 * np.sqrt(max(1 - max(s_ - .55, 0) ** 2 / .45 ** 2, .03)); kd = al_(y, 3); z = al_(y, 2) + .12 * kd
            G.append([bm.verts.new((g_ * np.sign(np.cos(q)) * abs(np.cos(q)) ** .8, y, z + kd * np.sin(q) * (.80 * (1 - .22 * np.exp(-(np.cos(q) / .22) ** 2)) * (1 - .45 * max(s_ - .6, 0) / .4) if np.sin(q) > 0 else .30))) for q in np.arange(nd) * 2 * np.pi / nd])
        W = D[n // 2]
        for r in G:
            for v in r:
                v[yk] = 6
                if dv:
                    for g, w in W[dv].items(): v[dv][g] = w
        F = [[G[a][j], G[a + 1][j], G[a + 1][(j + 1) % nd], G[a][(j + 1) % nd]] for a in range(m) for j in range(nd)] + [G[0][::-1], G[-1]]; Y = [bm.faces.new(q) for q in F]; bmesh.ops.recalc_face_normals(bm, faces=Y)
        for g in Y:
            g.smooth = True
            for l in g.loops: q = l.vert.co; l[uv].uv = (u0 + w_ * (.75 + .2 * np.clip(q.x / .03, -1, 1)), v0 + w_ * (.1 + .8 * (q.y - y1) / (y0 - y1)))
        bmesh.ops.triangulate(bm, faces=Y)
    bm.to_mesh(o.data); bm.free(); o.data.update(); return dict(n=n, kose=X[-1])

# ---- goz kapagi
def goz_eksen(goz, S, yan=1):
    """goz: tur dosyasindaki GOZ. Donen: merkez, R, u (kose ekseni), bak, w (yukari)"""
    m = V3(yan, 1, 1); c = V3(goz['c']) * S * m; b = bir(V3(goz['bak']) * m); u = bir(np.cross((0, 0, 1), b)); w = np.cross(b, u); e = np.radians(goz['egim']) * yan; return c, goz['R'] * S, np.cos(e) * u + np.sin(e) * w, b, np.cos(e) * w - np.sin(e) * u
def kapak_ekle(o, goz, S, kare, yer, kenar, boy, r, kemik, nt=8, nf=5, kirpik=.035, uz=(1., 1.), don=0., alt_pay=.03, koyu=None):
    """Kapali kure dilimi (portakal dilimi): kenari 'kenar' derecede (0 = goz ekseni, + yukari), 'boy' derece genis, r: goz yaricapina oran. kirpik: kenarin disari tasmasi. Butun nokta tek kemige.
    uz: (burun, sakak) yanina uzama. Kapak goz ekseni boyunca uzar, donerken yine kendi ustunde kayar; koseye yetismezse kapali gozde koyu aralik kalir. don (kapanma derecesi) verilirse uzayan uclar, donus boyunca derinin alt_pay*R altinda kalacak kadar iceri cekilir; verilmezse uclar deriden cikar. koyu(nokta) -> True: o deri noktasi goz cizgisi boyasi; kapaliyken uc onun USTUNDE kalir (yoksa kosede koyu leke gorunur), tuyun altinda kalir.
    kare: (u0, v0, en); v 0 = kenar (kirpik), 1 = arka."""
    bm = bmesh.new(); bm.from_mesh(o.data); uv = bm.loops.layers.uv.active; yk = bm.verts.layers.int.get('yuz') or bm.verts.layers.int.new('yuz'); dv = bm.verts.layers.deform.verify(); y = 1 if yer == 'ust' else -1; u0, v0, w_ = kare
    deri = BVHTree.FromPolygons([v.co[:] for v in bm.verts], [[v.index for v in g.verts] for g in bm.faces if all(v[yk] == 0 for v in g.verts)]) if don else None
    for yan, ek in ((1, '.L'), (-1, '.R')):
        gr = (o.vertex_groups.get(kemik + ek) or o.vertex_groups.new(name=kemik + ek)).index; c, R, u, b, w = goz_eksen(goz, S, yan); T = np.radians(np.linspace(-90, 90, nt + 1)); F_ = np.radians(kenar + y * boy * np.linspace(0, 1, nf + 1)); yeni = []
        us = lambda t: np.sin(t) * (uz[1] if np.sin(t) * yan > 0 else uz[0])
        def n(p):
            q = p - c
            if deri and yan * (q @ u) > .72 * R:                                              # yalniz sakak ucu (burun yaninda deri one yukselir, uc zaten altinda): donusun her aninda derinin altinda kal
                en = np.linalg.norm(q)
                for i_, a in enumerate(np.radians(-y * don * np.linspace(0, 1, 9))):
                    e = q @ b * np.array([np.cos(a), np.sin(a)]) + q @ w * np.array([-np.sin(a), np.cos(a)]); z = (q @ u) * u + e[0] * b + e[1] * w; h = deri.ray_cast(Vector(c), Vector(bir(z)))
                    if h[0] is not None and not (koyu and i_ > 4 and koyu(h[0])): en = min(en, max(h[3] - alt_pay * R, 1.035 * R))
                p = p + (c + bir(q) * en - p) * sm((abs(q @ u) / R - .72) / .30)              # yumusak gecis: kirpik cizgisi basamak yapmasin
            v = bm.verts.new(p); v[yk] = 7 if yer == 'ust' else 8; v[dv][gr] = 1.; return v
        K = [n(c + R * r * us(t) * u) for t in (T[0], T[-1])]; G = [[K[0]] + [n(c + R * (r + kirpik * (i == 0) * np.cos(t)) * (us(t) * u + np.cos(t) * (np.cos(f) * b + np.sin(f) * w))) for t in T[1:-1]] + [K[1]] for i, f in enumerate(F_)]
        def yuz(vs, us):
            t = [(v, a) for k, (v, a) in enumerate(zip(vs, us)) if v not in vs[:k]]; g = bm.faces.new([v for v, _ in t]); g.smooth = True; yeni.append(g)
            for l, (_, a) in zip(g.loops, t): l[uv].uv = (u0 + w_ * (.05 + .9 * a[0]), v0 + w_ * (.05 + .9 * a[1]))
        for i in range(nf):
            for j in range(nt): yuz([G[i][j], G[i][j + 1], G[i + 1][j + 1], G[i + 1][j]], [(j / nt, i / nf), ((j + 1) / nt, i / nf), ((j + 1) / nt, (i + 1) / nf), (j / nt, (i + 1) / nf)])
        for j in range(nt): yuz([G[0][j], G[0][j + 1], G[-1][j + 1], G[-1][j]], [(j / nt, 0), ((j + 1) / nt, 0), ((j + 1) / nt, .02), (j / nt, .02)])      # arka: kurenin icinden gecen kapama
        bmesh.ops.recalc_face_normals(bm, faces=yeni); bmesh.ops.triangulate(bm, faces=[g for g in yeni if len(g.verts) > 3])
    bm.normal_update(); bm.to_mesh(o.data); bm.free(); o.data.update()

# ---- kemik ve agirlik
def kemik_ekle(arm, K):
    """rig.iskelet ile ayni liste: [(kemik, ebeveyn, bas, uc, bukulme yonu)]; '.L' verince '.R' de kurulur. Var olan kemige dokunmaz."""
    vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; arm.hide_set(False); arm.select_set(True); vl.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); E = arm.data.edit_bones
    for ad, eb, b, u, z in K:
        for t in ((1, -1) if ad.endswith('.L') else (1,)):
            m = V3(t, 1, 1); es = lambda n: n[:-1] + 'R' if t < 0 and n.endswith('.L') else n; assert es(ad) not in E, 'kemik zaten var: ' + ad
            x = E.new(es(ad)); x.head = Vector(V3(b) * m); x.tail = Vector(V3(u) * m); x.align_roll(Vector(V3(z) * m)); x.parent = E[es(eb)]; x.use_connect = False
    bpy.ops.object.mode_set(mode='OBJECT')
def yay(E, sabit, deger, tur=1500):
    """Ag uzerinde yumusak gecis: 'sabit' noktalar degerinde kalir, arasi komsu ortalamasi (sicaklik gibi) yayilir. Yarigi atlamaz, cunku orada kenar yoktur."""
    n = len(deger); der = np.bincount(E.ravel(), minlength=n).clip(1); w = deger.copy()
    for _ in range(tur): t = np.bincount(E[:, 0], w[E[:, 1]], n) + np.bincount(E[:, 1], w[E[:, 0]], n); w = np.where(sabit, deger, t / der)
    return w
def cene_agirlik(o, arm, f, H, arka, alt, on=.72, ust=.004, kemik='Jaw', bas='Head'):
    """Cene payi: alt dudak ve cene ucu 1, ust dudak 0, arasi yayilir. arka: bu y'den gerisi 0. alt: bu z'nin altinda 0 (gogus). Yalniz Head'den alinir."""
    ad = [g.name for g in o.vertex_groups] + ([kemik] if kemik not in o.vertex_groups else []); W = np.c_[oku(o, [g.name for g in o.vertex_groups]), np.zeros(len(o.data.vertices))][:, :len(ad)]; P, E = nokta(o), komsu(o); h, t, _ = f(P); yk = np.array([a.value for a in o.data.attributes['yuz'].data]); j, b = ad.index(kemik), ad.index(bas)
    tk = np.array([a.value for a in o.data.attributes['tutam'].data]) if 'tutam' in o.data.attributes else np.zeros(len(P), int)
    sifir = (P[:, 1] > arka) | (P[:, 2] < alt) | (W[:, b] < .995) | (yk == 1) | (yk == 3) | (yk >= 7) | (tk > 0) | ((yk == 0) & (h > ust) & (t < 1.)) | ((yk == 0) & (h > .03 * H) & (t >= 1)); dk = (yk == 2) | (yk == 4); bir_ = dk | ((yk == 0) & (h < -ust) & (t < on * .9) & ~sifir)
    w = yay(E, sifir | bir_, np.where(dk, np.clip((1 - t) / (1 - on), 0, 1), bir_ * 1.)); w = sm(w)      # dudak: 'on'a kadar tam, koseye dogru yumusakca 0
    if (yk == 6).any():                                                             # dil: tabanin ayni derinlikteki payindan biraz az; cok olursa ceneden cikar, yanina gore alinirsa taban dilin ortasindan cikar
        T_ = np.flatnonzero(yk == 4); y_ = P[T_, 1]; ks = np.linspace(y_.min(), y_.max(), 13); g_ = .5 * (ks[1] - ks[0]); m_ = [np.average(w[T_], weights=np.exp(-((y_ - k) / g_) ** 2) + 1e-9) for k in ks]; w[yk == 6] = .93 * np.interp(P[yk == 6, 1], ks, m_)
    w[w < .01] = 0; eski = W.copy(); W[:, j] = w * W[:, b]; W[:, b] *= 1 - w
    if kemik not in o.vertex_groups: o.vertex_groups.new(name=kemik)
    for i in np.flatnonzero(w > 0): o.vertex_groups[kemik].add([int(i)], float(W[i, j]), 'REPLACE'); o.vertex_groups[bas].add([int(i)], float(W[i, b]), 'REPLACE')      # oteki noktalara hic dokunma: eski hareket birebir kalir
    print('cene: tam %d nokta, gecis %d nokta' % ((w > .99).sum(), ((w > .01) & (w < .99)).sum())); return w

# ---- olcu
def goz_olc(o, goz_o, goz, S, uzak=4.):
    """Goz onunden 61x61 isin: gorunen goz payi (durus = 1 olsun diye payda ayri verilir) ve kapagin kureden en az payi (mm)."""
    P = al(o); T = np.array([t.vertices[:] for t in (o.data.calc_loop_triangles(), o.data.loop_triangles)[1]]); G = al(goz_o); Tg = np.array([t.vertices[:] for t in (goz_o.data.calc_loop_triangles(), goz_o.data.loop_triangles)[1]]); A, B = BVHTree.FromPolygons(P.tolist(), T.tolist()), BVHTree.FromPolygons(G.tolist(), Tg.tolist()); return P, T, A, B
def gorunen_goz(o, goz_o, goz, S, M=None):
    """M: Head kemiginin durustan bu yana donusumu (4x4). Donen: iki gozde onden gorunen goz isini sayisi."""
    P, T, A, B = goz_olc(o, goz_o, goz, S); n = 0
    for yan in (1, -1):
        c, R, u, b, w = goz_eksen(goz, S, yan)
        if M is not None: c = V3(M @ Vector(c)); m3 = np.array(M.to_3x3()); u, b, w = m3 @ u, m3 @ b, m3 @ w
        for i in np.linspace(-1.2, 1.2, 61):
            for j in np.linspace(-1.2, 1.2, 61):
                q = Vector(c + R * (i * u + j * w + 4 * b)); d = Vector(-b); a, g = A.ray_cast(q, d), B.ray_cast(q, d); n += g[0] is not None and (a[0] is None or g[3] < a[3])
    return n
def kapak_payi(o, goz_o, goz, S, M=None):
    """Kapak yuzunun goz kuresinin disinda kalma payi, mm (en az). Eksi = goz kapaktan cikiyor."""
    P, T, A, B = goz_olc(o, goz_o, goz, S); yk = np.array([a.value for a in o.data.attributes['yuz'].data]); en = 9e9
    for yan in (1, -1):
        c, R, u, b, w = goz_eksen(goz, S, yan); c = V3(M @ Vector(c)) if M is not None else c
        for no in (7, 8):
            t = T[(yk[T] == no).all(1)]; t = t[np.linalg.norm(P[t].mean(1) - c, axis=1) < 1.3 * R]; K_ = BVHTree.FromPolygons(P.tolist(), t.tolist())
            for s in ((1/3, 1/3, 1/3), (.5, .5, 0), (0, .5, .5), (.5, 0, .5)):
                for q in np.tensordot(P[t], s, axes=(1, 0)):                          # disaridan merkeze isin: kapagin dis yuzu kac mm disarida
                    d = bir(q - c); h = K_.ray_cast(Vector(c + 2 * R * d), Vector(-d)); en = min(en, (R - h[3]) * 1000) if h[0] is not None else en
    return en
