# -*- coding: utf-8 -*-
"""Yogun kafa sculpt'indan yuz rig'ine uygun oyun agi (TASLAK). Kafa birimi: cene z=-1, tepe z=+1, -Y'ye bakar, X simetrik (blendwright:sculpt kafasi).
    A = kafa_ag(blend, onbellek)         # A: P, F, renk, bolge (nokta numaralari), isaret
Goz ve agiz cevresi halka halka kurulur ve sculpt'a oturtulur; kalan (kafatasi, kulak, boyun) seyreltilmis sculpt'tir, orasi zaten bukulmez. Iki parca arasi ucgenle dikilir.
Sculpt'ta agiz kapali tek yuzeydir: dudak cizgisinden yarilir, iceri torba, dis ve dil konur."""
import bpy, bmesh, math, os, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import delaunay_2d_cdt
V3 = lambda *a: np.array(a if len(a) == 3 else a[0], float)
def bir(a): a = np.asarray(a, float); return a / max(np.linalg.norm(a), 1e-12)
def sm(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def oku_ag(o):
    me = o.data; P = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', P); P = P.reshape(-1, 3); M = np.array(o.matrix_world); P = P @ M[:3, :3].T + M[:3, 3]; me.calc_loop_triangles(); T = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', T); T = T.reshape(-1, 3)
    C = None; r = me.color_attributes.get('Renk')
    if r and r.domain == 'POINT': C = np.empty(len(P) * 4, np.float32); r.data.foreach_get('color', C); C = C.reshape(-1, 4)[:, :3]
    return P, T, C
def icinde(Q, K):
    """Q noktalari K cokgeninin icinde mi (2B)"""
    x, y = Q[:, 0], Q[:, 1]; s = np.zeros(len(Q), bool); n = np.roll(K, -1, 0)
    for (ax, ay), (bx, by) in zip(K, n): m = (ay > y) != (by > y); s ^= m & (x < (bx - ax) * (y - ay) / ((by - ay) if by != ay else 1e-12) + ax)
    return s
def seyrelt(blend, onbellek, hedef):
    """Yogun kafadan seyrek kopya; hedef: (yuz, kulak, kalan, kas) ucgen sayisi; kas ayri, cunku kasin rengi nokta rengidir. Bolge bolge seyreltilir (Decimate'in nokta grubu bir yani kilitleyip otekini coker). ~1 dk surer, sonuc onbellege yazilir."""
    if os.path.exists(onbellek): z = np.load(onbellek); return z['P'], z['T']
    o = bpy.data.objects['kafa']; k = o.copy(); k.data = o.data.copy(); bpy.context.scene.collection.objects.link(k); m = k.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, 200000 / (2 * len(k.data.polygons))); me = bpy.data.meshes.new_from_object(k.evaluated_get(bpy.context.evaluated_depsgraph_get())); k.modifiers.clear(); k.data = me
    vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; k.select_set(True); vl.objects.active = k; bpy.context.tool_settings.mesh_select_mode = (False, False, True)
    def sinif(p): return 3 if .05 < abs(p[0]) < .62 and .02 < p[2] < .27 and p[1] < -.3 else 0 if p[1] < -.05 and p[2] > -1.12 and not (abs(p[0]) > .60 and p[1] > -.2) else 1 if abs(p[0]) > .56 and -.2 <= p[1] < .5 and -.6 < p[2] < .3 else 2
    for b in range(4):
        F = np.array([sinif(q.center) == b for q in me.polygons]); me.vertices.foreach_set('select', np.zeros(len(me.vertices), bool)); me.edges.foreach_set('select', np.zeros(len(me.edges), bool)); me.polygons.foreach_set('select', F); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.decimate(ratio=min(1, hedef[b] / max(F.sum(), 1))); bpy.ops.object.mode_set(mode='OBJECT'); print('seyrelt bolge', b, int(F.sum()), '-> toplam', len(me.polygons))
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges[:], dist=.004); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bmesh.ops.beautify_fill(bm, faces=bm.faces[:], edges=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(9) < .25 and all(sinif(f.calc_center_median()) != 3 for f in e.link_faces)], method='ANGLE'); bm.to_mesh(me); bm.free()      # bolge sinirindaki kiymik ucgenler
    P, T, _ = oku_ag(k); bpy.data.objects.remove(k); np.savez(onbellek, P=P, T=T); return P, T

class Ag:
    """nokta/yuz biriktirici"""
    def __init__(s): s.P, s.F, s.B = [], [], {}
    def n(s, p, *bolge):
        s.P.append(tuple(float(x) for x in p)); i = len(s.P) - 1; [s.B.setdefault(b, []).append(i) for b in bolge]; return i
    def serit(s, a, b, kapali=False, ters=False):
        n = len(a)
        for i in range(n if kapali else n - 1):
            j = (i + 1) % n; f = [a[i], a[j], b[j], b[i]]; f = [x for k, x in enumerate(f) if x != f[k - 1]]
            if len(f) > 2: s.F.append(f[::-1] if ters else f)

def kafa_ag(blend, onbellek, yan=14., N=16, M=13, hedef=(12000, 4000, 4000, 7000), kose_x=.215, dis=True):
    bpy.ops.wm.open_mainfile(filepath=blend, load_ui=False); O = bpy.data.objects; DP, DT, DC = oku_ag(O['kafa']); T3 = BVHTree.FromPolygons(DP.tolist(), DT.tolist()); g = O['goz']; c = V3(g.location); R = float(np.linalg.norm(oku_ag(g)[0] - c, axis=1).max()) / .96
    a = oku_ag(O['goz_aki']); AK = BVHTree.FromPolygons(a[0].tolist(), a[1].tolist()); ACI = a[2], a[1]; y_ = math.radians(yan); u, w, f = V3(math.cos(y_), math.sin(y_), 0), V3(0, 0, 1), V3(math.sin(y_), -math.cos(y_), 0)
    LP, LT = seyrelt(blend, onbellek, hedef); A = Ag(); dun = lambda x, y, h: c + R * (x * u + y * w + h * f)
    def ten(x, y): h = T3.ray_cast(Vector(dun(x, y, 4)), Vector(-f)); return -9 if h[0] is None else (V3(h[0]) - c) @ f / R
    def aki(x, y):                                                                           # goz yuzeyi: kure ile koselere uzanan ak'in ondeki
        h = AK.ray_cast(Vector(dun(x, y, 4)), Vector(-f)); k = math.sqrt(max(1 - x * x - y * y, 0)); return max(k, -9 if h[0] is None else (V3(h[0]) - c) @ f / R) if h[0] is not None or k > 0 else 0.
    # ---- goz acikligi: sculpt'ta goz yuzeyinin gorundugu yer
    gor = lambda x, y: aki(x, y) > ten(x, y)
    def aralik(x):
        Y = np.arange(-1.1, .9, .03); G = np.array([gor(x, q) for q in Y])
        if not G.any(): return None
        def ince(a_, b_):
            for _ in range(9): m = (a_ + b_) / 2; a_, b_ = (m, b_) if gor(x, m) else (a_, m)
            return a_
        i = np.flatnonzero(G); return ince(Y[i[0]], Y[i[0]] - .03), ince(Y[i[-1]], Y[i[-1]] + .03)
    X = [q for q in np.arange(-1.7, 1.7, .05) if aralik(q)]; uc = []
    for q, s in ((X[0], -.05), (X[-1], .05)):
        a_, b_ = q, q + s
        for _ in range(7): m = (a_ + b_) / 2; a_, b_ = (m, b_) if aralik(m) else (a_, m)
        uc.append(a_)
    xg, xo = uc; xi = xg - .075; j_ = np.arange(N + 1); xs = (xi + xo) / 2 - (xo - xi) / 2 * np.cos(np.pi * j_ / N); ar = [aralik(np.clip(x, xg + .002, xo - .002)) for x in xs]; yu, yl = np.array([a_[1] for a_ in ar]), np.array([a_[0] for a_ in ar]); yu[0] = yl[0] = (yu[0] + yl[0]) / 2; yu[-1] = yl[-1] = (yu[-1] + yl[-1]) / 2; print('goz: aciklik x %.2f..%.2f, orta y %.2f..%.2f (R kati)' % (xi, xo, yl[N // 2], yu[N // 2]))
    th = np.pi * j_ / N; n2 = np.c_[-np.cos(th) * .9, np.sin(th)]; n2 /= np.linalg.norm(n2, axis=1, keepdims=True)
    halka = [(j, 1) for j in range(N + 1)] + [(j, -1) for j in range(N - 1, 0, -1)]          # ic kose -> ust -> dis kose -> alt
    def halka2(d_ust, d_alt): return np.array([(xs[j], yu[j] if s > 0 else yl[j]) + n2[j] * (1, s) * ((d_ust if s > 0 else d_alt) if 0 < j < N else (d_ust + d_alt) / 2) * (1 - .45 * (1 - sm((xs[j] - xi) / .8)) * sm(abs(d_ust) / .6)) for j, s in halka])
    G = []
    for k, (du, da) in enumerate(((.42, .42), (.16, .16), (-.03, -.03), (.02, .02), (.09, .07), (.18, .15), (.26, .26), (.32, .38), (.42, .50), (.60, .65), (.85, .82), (1.12, 1.0))):
        H = halka2(du, da); r = []
        for (j, s), (x, y) in zip(halka, H):
            ic = k < 3; t = ten(x, y); h = (aki(x, y) + (.032, .030, .035)[k]) if ic else t
            if ic and k < 2: h = min(h, max(t - .02, aki(x, y) + .004))
            ad = ('ust_kapak' if s > 0 else 'alt_kapak') if 0 < j < N else 'kapak_kose'; r.append(A.n(dun(x, y, h), 'goz', ad + ('_ic' if ic else ''), 'goz_halka%d' % k))
        if G: A.serit(G[-1], r, True)
        G.append(r)
    goz_dis = halka2(1.12, 1.0)
    # ---- agiz: dudak cizgisi = sculpt'taki olugun dibi
    def on(x, z): h = T3.ray_cast(Vector((x, -3, z)), Vector((0, 1, 0))); return h[0].y if h[0] else 0.
    def oluk(x):                                                                             # dudak arasi: iki yanindan en derin dar oluk / the deepest narrow groove
        Z = np.arange(-.80, -.42, .0015); Y = np.array([on(x, z) for z in Z]); e = Y - .5 * (np.interp(Z - .024, Z, Y) + np.interp(Z + .024, Z, Y)); i = 16 + int(e[16:-16].argmax()); return Z[i], e[i]
    z0, dr = np.median([oluk(x) for x in (0, .03, .06, .09)], axis=0); z1, z2 = (-.655, -.575) if abs(z0 + .615) < .03 else (z0 - .04, z0 + .04); dz = 0. if z1 == -.655 else z0 + .617          # dz: dis ve dil dudakla birlikte kayar / teeth and tongue follow the lip line
    if dr < .004: print('UYARI agiz: dudak cizgisi belirgin degil (%.4f) / WARNING mouth: no clear lip line' % dr)
    qx = np.linspace(0, kose_x * .93, 16); qz = [];
    for x in qx: Z = np.arange(z1, z2, .0015); Y = np.array([on(x, z) for z in Z]); ev = Y - np.interp(Z, [Z[0], Z[-1]], [Y[0], Y[-1]]); qz.append(Z[ev.argmax()])
    qz = np.array(qz); qz = np.array([np.average(qz, weights=np.exp(-((qx - x) / .014) ** 2) + np.exp(-((qx + x) / .014) ** 2)) for x in qx]); zs = lambda x: np.interp(np.minimum(abs(x), kose_x), qx, qz); print('agiz: cizgi z %.3f (orta) %.3f (kose), uydurma sapmasi %.4f' % (zs(0), zs(kose_x), np.abs(zs(qx) - qz).max()))
    ps = np.pi / 2 * np.arange(M + 1) / M; hal = [(i, 1) for i in range(M + 1)] + [(i, -1) for i in range(M - 1, -1, -1)]; RG = [(0, 0, 0), (.005, .008, .009), (.011, .020, .023), (.018, .033, .040), (.026, .046, .058), (.035, .059, .076), (.046, .074, .095), (.060, .094, .117), (.080, .122, .145)]; K = []
    for k, (e, hu, hl) in enumerate(RG):
        r = []
        for i, s in hal:
            x = (kose_x + e) * math.sin(ps[i]); z = zs(x) + (hu if s > 0 else -hl ) * math.cos(ps[i]); b = 'dudak_kose' if i == M else 'ust_dudak' if s > 0 else 'alt_dudak'; r.append(A.n((x, on(x, z) + (.0012 if k == 0 and s < 0 and i < M else 0), z), 'agiz', b, 'agiz_halka%d' % k))
        K.append(r)
        if k: A.serit(K[-2], r)
    agiz_dis = np.array([(A.P[i][0], A.P[i][2]) for i in K[-1]])
    # agiz ici: dudagin arkasi, disin onundeki bosluk, damak/taban, dip
    once = K[0]
    for k, (ge, ya, yk) in enumerate(((.004, 1., .010), (.022, .99, .040), (.030, .98, .085), (.075, .93, .110), (.20, .86, .095), (.34, .70, .07), (.42, .35, .035))):
        r = []
        for i, s in hal:
            q = A.P[K[0][i if s > 0 else 2 * M - i]]; x = q[0] * ya; b = 'agiz_ic_kose' if i == M else 'agiz_ic_ust' if s > 0 else 'agiz_ic_alt'; r.append(A.n((x, q[1] + ge, zs(q[0]) + s * yk * max(math.cos(ps[i]), 0) ** .6), 'agiz_ic', b))
        A.serit(r, once); once = r
    d_ = A.n((0, A.P[once[0]][1] + .02, zs(0)), 'agiz_ic', 'agiz_ic_kose'); A.serit([d_] * len(once), once)
    # ---- dis ve dil: yarim kurulur
    if dis:
        def kemer(x): return -.800 + 3.0 * x * x
        for ad, z0, z1, geri in (('ust_dis', -.520 + dz, -.628 + dz, 0.), ('alt_dis', -.735 + dz, -.622 + dz, .016)):
            en = [0, .037, .067, .099, .131, .160, .185] if ad == 'ust_dis' else [0, .024, .050, .080, .110, .142, .172]; S = []
            for q in range(len(en) - 1):
                for t in np.linspace(.03, .97, 5): S.append((en[q] + (en[q + 1] - en[q]) * t, abs(2 * t - 1)))
            S[0] = (0., 1.); yon = 1 if z1 > z0 else -1; satir = []
            for x, t in S:
                y = kemer(x) + geri; o_ = .004 * t ** 4; e_ = .010 * t ** 6; satir.append([(x, y + .012 + o_, z0), (x, y + o_, z0 + (z1 - z0) * .45), (x, y + o_ + .002, z1 - yon * (.006 + e_)), (x, y + o_ + .010, z1 - yon * e_), (x, y + .030, z1 - yon * (.004 + e_)), (x, y + .040, z0)])
            I = [[A.n(p, ad) for p in s_] for s_ in satir]
            for a_, b_ in zip(I, I[1:]): A.serit(a_, b_, ters=(ad != 'ust_dis'))
        I = []
        for t in np.linspace(0, 1, 9):
            y = -.755 + .33 * t; ge = .115 * math.sin(math.pi * min(.5, .08 + .8 * t)) ** .7; ka = .034 * math.sin(math.pi * min(.5, .10 + .9 * t)) ** .7; z = dz - .672 + .02 * math.sin(t * 2.2); I.append([A.n((0 if v in (0, 8) else ge * math.sin(math.pi * v / 8), y, z + ka * math.cos(math.pi * v / 8) - (.007 if v == 0 else 0)), 'dil') for v in range(9)])
        for a_, b_ in zip(I, I[1:]): A.serit(b_, a_)
        q = A.n((0, -.760, dz - .672), 'dil'); A.serit(I[0], [q] * 9)
    # ---- goz kuresi ve kose dolgusu
    TH = [0, .09, .165, .19, .26, .36, .43, .475, .52, .60, .75, .95, 1.2, 1.6, 2.2]; SG = 32; RB = 1 - .004; once = None; kab = lambda t: 1 + .020 * (1 - sm(t / .56))
    for t in TH[1:]:
        r = [A.n(c + R * RB * kab(t) * V3(math.sin(t) * math.cos(p), -math.cos(t), math.sin(t) * math.sin(p)), 'goz_kure', 'iris%d' % (TH.index(t))) for p in np.arange(SG) * 2 * np.pi / SG]
        if once is None: m_ = A.n(c + R * RB * kab(0) * V3(0, -1, 0), 'goz_kure', 'iris0'); A.serit([m_] * SG, r, True, ters=True)      # bakis duz one; kapaklar disa donuk
        else: A.serit(once, r, True, ters=True)
        once = r
    for s in (-1, 1):                                                                        # kosedeki ak ve pinar: kafaya bagli, kure onun altinda doner
        x0, x1 = (.80, xo + .22) if s > 0 else (-.62, xi - .22); GX, GY = np.linspace(x0, x1, 15), np.linspace(-.75, .55, 19); I = []
        for i, x in enumerate(GX):
            r = []
            for y in GY:
                y2 = np.interp(x, xs, (yu + yl) / 2) + y * (1 if abs(x) < 1 else .6); h = AK.ray_cast(Vector(dun(x, y2, 4)), Vector(-f)); h = (V3(h[0]) - c) @ f / R if h[0] else 0.; h -= .05 * (1 - sm((math.hypot(x, y2) - (.80 if s > 0 else .70)) / (.12 if s > 0 else .20))); r.append(A.n(dun(x, y2, h if gor(x, y2) else min(h, ten(x, y2) - .04)), 'goz_ak'))
            I.append(r)
        for a_, b_ in zip(I, I[1:]): A.serit(a_, b_, ters=s > 0)     # Unity arka yuzu cizmez: ters kalirsa kosede delik gorunur
    # ---- kalan kafa: yarisi alinir, goz ve agiz yeri acilir, aradaki bosluk ucgenle dikilir
    bm = bmesh.new(); V = [bm.verts.new(p) for p in LP]; [bm.faces.new([V[i] for i in t]) for t in {tuple(sorted(t)): t for t in LT.tolist() if len(set(t)) == 3}.values()]; 
    for v in bm.verts: v.co.x = 0 if abs(v.co.x) < .010 else v.co.x                           # orta cizgide kiymik ucgen kalmasin
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=1e-5, plane_co=(0, 0, 0), plane_no=(1, 0, 0), clear_inner=True); 
    for v in bm.verts: v.co.x = 0 if v.co.x < 1e-4 else v.co.x
    bmesh.ops.triangulate(bm, faces=bm.faces); bm.verts.ensure_lookup_table(); bm.verts.index_update(); Q = np.array([v.co[:] for v in bm.verts])
    e2 = np.c_[(Q - c) @ u, (Q - c) @ w] / R; ef = (Q - c) @ f / R; om = goz_dis.mean(0); m1 = icinde(e2, om + (goz_dis - om) * 1.10) & (ef > -.8); a2 = Q[:, [0, 2]]; am = np.array([0, zs(0)]); ge = am + (agiz_dis - am) * 1.13; ge = np.r_[[[-.1, ge[0][1]]], ge, [[-.1, ge[-1][1]]]]; m2 = icinde(a2, ge) & (Q[:, 1] < -.55)
    sil = [x for x in bm.faces if any(m1[v.index] or m2[v.index] for v in x.verts)]; bmesh.ops.delete(bm, geom=sil, context='FACES')
    for _ in range(30):                                                                      # delik kenarinda sivri disler kalmasin
        s_ = [x for x in bm.faces if sum(len(e.link_faces) == 1 and not all(abs(v.co.x) < 1e-6 for v in e.verts) for e in x.edges) >= 2 and x.calc_center_median().z > -1.1]
        if not s_: break
        bmesh.ops.delete(bm, geom=s_, context='FACES')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS'); bm.verts.index_update(); bm.verts.ensure_lookup_table(); ek = {v.index: A.n(v.co, 'kafa') for v in bm.verts}
    for x in bm.faces: A.F.append([ek[v.index] for v in x.verts])
    ko = {}
    for e in bm.edges:
        if len(e.link_faces) == 1 and not all(abs(v.co.x) < 1e-6 for v in e.verts) and e.verts[0].co.z > -1.3: a_, b_ = e.verts; ko.setdefault(ek[a_.index], []).append(ek[b_.index]); ko.setdefault(ek[b_.index], []).append(ek[a_.index])
    bm.free(); parca = []
    while ko:
        bas = next((k for k, v in ko.items() if len(v) == 1), next(iter(ko))); L = [bas]; simdi = bas
        while ko.get(simdi):
            s_ = ko[simdi].pop(); ko[s_].remove(simdi)
            if not ko[simdi]: ko.pop(simdi)
            L.append(s_); simdi = s_
            if s_ == bas: break
        ko = {k: v for k, v in ko.items() if v}; parca.append(L)
    parca = sorted(parca, key=len)[::-1][:2]; print('dikis: delik cevreleri', [len(x) for x in parca]); P = np.array(A.P); say = 0
    for L in parca:
        goz = L[0] == L[-1]; L = L[:-1] if goz else L; pr = (lambda q: np.c_[(q - c) @ u, (q - c) @ w] / R) if goz else (lambda q: q[:, [0, 2]] * 8); D = G[-1] if goz else K[-1]; ho, hi = pr(P[L]), pr(P[D]); idx = L + D; a_, b_ = len(L), len(D); ke = [(i, (i + 1) % a_) for i in range(a_ if goz else a_ - 1)] + [(a_ + i, a_ + (i + 1) % b_) for i in range(b_ if goz else b_ - 1)]
        r = delaunay_2d_cdt([Vector(q) for q in np.r_[ho, hi]], ke, [], 0, 1e-7); assert len(r[0]) == len(idx), 'dikis: cizgiler kesisiyor (%d ek nokta), halka ile delik cakisti' % (len(r[0]) - len(idx)); cen = np.array([np.mean([r[0][i] for i in t], 0) for t in r[2]])
        if goz: ok = icinde(cen, ho) & ~icinde(cen, hi)
        else: ok = icinde(cen, np.r_[ho, hi[::-1] if np.linalg.norm(hi[-1] - ho[-1]) < np.linalg.norm(hi[0] - ho[-1]) else hi])
        om_ = [r[3][i][0] for i in range(len(r[0]))]
        for t, k_ in zip(r[2], ok):
            if k_: A.F.append([idx[om_[i]] for i in t]); say += 1
    print('dikis ucgeni', say)
    # ---- aynala
    P = np.array(A.P); P[abs(P[:, 0]) < 1e-5, 0] = 0; n = len(P); orta = P[:, 0] == 0; es = np.arange(n); es[~orta] = n + np.arange((~orta).sum()); PP = np.r_[P, P[~orta] * (-1, 1, 1)]; F = A.F + [[int(es[i]) for i in t[::-1]] for t in A.F]; F = [t for t in F if len(set(t)) == len(t)]; B = {}
    for k, v in A.B.items(): v = np.array(v); B[k] = np.unique(np.r_[v, es[v]])
    # ---- renk
    PR = {'agiz_ic': (.22, .045, .04), 'dil': (.42, .12, .11), 'ust_dis': (.72, .66, .55), 'alt_dis': (.68, .62, .51)}; C = np.zeros((len(PP), 3)); ren = np.r_[B['goz'], B['agiz'], B['kafa']]
    for i in ren: _, _, k, _ = T3.find_nearest(Vector(PP[i])); C[i] = DC[DT[k]].mean(0)
    for k, v in PR.items(): C[B[k]] = v
    for k, v in (('ust_kapak_ic', (.035, .018, .014)), ('alt_kapak_ic', (.42, .17, .13)), ('kapak_kose_ic', (.38, .15, .12))): C[B[k]] = v
    for i in B['goz_ak']: _, _, k, _ = AK.find_nearest(Vector(PP[i] * (np.sign(PP[i, 0]), 1, 1))); C[i] = ACI[0][ACI[1][k]].mean(0)
    ir = O['iris'].data.color_attributes['Renk'].data; IC = np.empty(len(ir) * 4, np.float32); ir.foreach_get('color', IC); IC = IC.reshape(-1, 4)[:, :3]; q = IC.sum(1); IC = IC[q > np.percentile(q, 45)].mean(0); rg = np.random.default_rng(3); AKR = np.median(ACI[0], 0); AKR = V3(.62, .58, .54); xk = abs((PP[B['goz_ak']] * [1, 1, 1] * np.c_[np.sign(PP[B['goz_ak'], 0]), np.ones((len(B['goz_ak']), 2))] - c) @ u) / R; k_ = sm((xk - .82) / .25)[:, None]; C[B['goz_ak']] = AKR * (1 - k_) + C[B['goz_ak']] * k_
    for k in range(len(TH)): v = B['iris%d' % k]; ton = rg.uniform(.75, 1.25, len(v))[:, None]; C[v] = {0: V3(0, 0, 0) + .002, 1: V3(0, 0, 0) + .002, 2: V3(0, 0, 0) + .002, 3: IC * .6, 4: IC * 1.5, 5: IC * 1.25, 6: IC * .8, 7: IC * .25, 8: AKR * .62}.get(k, AKR) * (ton if 3 <= k <= 6 else 1)
    print('ag: %d nokta, %d yuz, %d ucgen' % (len(PP), len(F), sum(len(t) - 2 for t in F)))
    return dict(P=PP, F=F, C=C, B=B, goz=dict(c=c, R=R, u=u, w=w, f=f, xs=xs, yu=yu, yl=yl, N=N), agiz=dict(kose=V3(A.P[K[0][M]]), orta=V3(A.P[K[0][0]]), M=M), DP=DP, DT=DT)
def nesne(ad, P, F, C):
    me = bpy.data.meshes.new(ad); me.from_pydata([tuple(p) for p in P], [], [list(map(int, t)) for t in F]); me.validate(); o = bpy.data.objects.new(ad, me); bpy.context.scene.collection.objects.link(o); r = me.color_attributes.new('Renk', 'FLOAT_COLOR', 'POINT'); r.data.foreach_set('color', np.c_[C, np.ones(len(C))].astype(np.float32).ravel()); me.color_attributes.active_color = r; me.shade_smooth(); return o
