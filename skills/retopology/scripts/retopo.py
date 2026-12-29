# -*- coding: utf-8 -*-
"""Kodla retopoloji: yogun formdan (sculpt) temiz dortgen ag. Yontem: halka + kafes -> bir kez bol -> yuzeye oturt -> gevset.

    F = Form(nesne)                      # kaynak: tek parca, kapali, olcegi uygulanmis; birim metre
    K = Kafes()                          # ayna=False: simetrisiz parca. ayna=True: yalniz +X yarisi kurulur, x=0 ortada kaynar
    A = [K.n('ad%d' % i, p) for i, p in enumerate(halka(F, merkez, eksen, yon, 8))]
    hep = K.boru(A, [halka(...), ...], 'kol'); K.kapak(hep[-1], F, 'uc', eksen)
    lod1 = K.nesne('X_LOD1'); lod0 = bol(lod1, 'X_LOD0'); surumler(lod0, lod1, F); denetle(lod0, F)
Uzunluk sinirlari formun boyuna gore olceklenir (F.olcek; 1 = 1,7 m'lik insan govdesi).

EN: code retopology, dense form (sculpt) -> clean quad mesh: rings + named cage -> subdivide once -> snap to the surface -> relax.
    Form(obj)       the source surface: one closed piece, transforms applied, metres. yukle(blend, name) returns such a copy
    Kafes()         the cage: named points + quads + seams (ayna=False: no mirroring; otherwise only the +X half is built)
    halka / yarim_halka / orta_halka   ring sampling on the form
    bol, surumler, denetle             subdivide, snap near + far versions, check
Length limits scale with the form (F.olcek; 1 = a 1.7 m human body). See references/api.md.
The curve helper `egri` is NOT here: it is in blendwright:sculpt's scripts/heykel.py.
"""
import bpy, bmesh, math, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
V3 = lambda *a: np.array(a if len(a) == 3 else a[0], float)
BOY = 2.0                                                # insan govdesinin kutu kosegeni, m
def bir(a): a = np.asarray(a, float); return a / max(np.linalg.norm(a), 1e-12)

def yukle(blend, ad):
    """.blend'i ac; ad nesnesinin modifier'lari ve dunya konumu islenmis, tek ve kapali KOPYASINI dondur. Kaynak dosya kaydedilmez.
    EN: opens the .blend and returns a single world-space copy of object `ad` with modifiers applied; reports open edges. The file is not saved."""
    bpy.ops.wm.open_mainfile(filepath=blend, load_ui=False); s = bpy.data.objects[ad]
    me = bpy.data.meshes.new_from_object(s.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(s.matrix_world); o = bpy.data.objects.new(ad + '_form', me); bpy.context.scene.collection.objects.link(o)
    bm = bmesh.new(); bm.from_mesh(me); kotu = sum(not e.is_manifold for e in bm.edges); bm.free(); print('form %d yuz, acik/bozuk kenar %d%s' % (len(me.polygons), kotu, '' if not kotu else '  UYARI: once formu kapat')); return o

class Form:
    """Kaynak yuzey: isin, en yakin nokta, normal."""
    def __init__(s, o):
        assert np.allclose(np.array(o.matrix_world), np.eye(4), atol=1e-6), 'formun konum/donus/olcegi uygulanmamis: yukle() kullan'
        s.o = o; me = o.data; n = len(me.vertices); P = np.empty(n * 3); me.vertices.foreach_get('co', P); s.P = P.reshape(-1, 3)
        s.T = BVHTree.FromPolygons([tuple(p) for p in s.P], [tuple(f.vertices) for f in me.polygons])
        s.boy = float(np.linalg.norm(np.ptp(s.P, axis=0))); s.olcek = s.boy / BOY
    def isin(s, p, d, uz=9.): h = s.T.ray_cast(Vector(p), Vector(bir(d)), uz); return None if h[0] is None else (V3(h[0]), V3(h[1]), h[3])
    def yakin(s, p): h = s.T.find_nearest(Vector(p)); return V3(h[0]), V3(h[1]), h[3]
    def oturt(s, p, n, uz=None):
        """p'yi n dogrultusunda ileri/geri yuzeye tasi; yuzeyin normali n ile ayni yone bakmali (komsu parmaga kacmasin)."""
        en = None; uz = uz or .03 * s.olcek
        for d in (n, -n):
            q = V3(p)
            for _ in range(3):
                h = s.isin(q, d, uz)
                if h is None: break
                m = np.linalg.norm(h[0] - p)
                if m > uz: break
                if h[1] @ n > .15:
                    if en is None or m < en[1]: en = (h[0], m)
                    break
                q = h[0] + d * 1e-5
        q, nn, m = s.yakin(p)
        if nn @ n > .15 and m <= uz and (en is None or m < en[1] * .6): return q
        return en[0] if en else V3(p)                                          # uygun yuzey yoksa yerinde kal

def yarim_halka(F, z, y0=0., n=8, sapma=lambda t: 0., esit=.75, sik=64):
    """Orta duzlemdeki govdenin yarim kesiti: 0 on orta (-Y) .. n arka orta (+Y), n+1 nokta. sapma(t): halkayi egmek icin z kaymasi.
    EN: horizontal half section of an upright body at height z: n+1 points from front middle (-Y) to back middle (+Y). sapma(t): z offset to tilt the ring."""
    R = []; bos = 0
    for k in range(sik + 1): a = math.pi * k / sik; h = F.isin((0, y0, z + sapma(k / sik)), (math.sin(a), -math.cos(a), 0)); R.append(h[0] if h else V3(0, y0, z)); bos += not h
    if bos: print('UYARI yarim_halka z=%.3f: %d/%d isin bosa gitti, merkez formun disinda' % (z, bos, sik + 1))
    R = np.array(R); L = np.insert(np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=1)), 0, 0); L /= L[-1]; u = np.linspace(0, 1, sik + 1)
    out = [np.array([np.interp(esit * np.interp(i / n, L, u) + (1 - esit) * i / n, u, R[:, c]) for c in range(3)]) for i in range(n + 1)]
    out[0][0] = out[n][0] = 0; return out

def halka(F, c, yon, bas, n, bas_i=0., sik=96, esit=.7, tavan=2.2):
    """c merkezinden yon'e dik duzlemde kesit; n nokta. bas: bas_i numarali noktanin baktigi yon. Sira yon cevresinde sag el kurali.
    esit: 1 = yay boyu esit, 0 = aci esit.
    EN: n points on the section through c perpendicular to yon; bas = direction of point number bas_i. esit: 1 = equal arc length, 0 = equal angle. tavan: rays longer than tavan x median are clipped."""
    yon = bir(yon); u = bir(np.asarray(bas) - (np.asarray(bas) @ yon) * yon); w = np.cross(yon, u); c = V3(c); R = []
    for k in range(sik):
        a = 2 * math.pi * k / sik; d = math.cos(a) * u + math.sin(a) * w; h = F.isin(c, d); R.append(None if h is None else np.linalg.norm(h[0] - c))
    dolu = [r for r in R if r]; assert dolu, 'halka: merkez %s formun disinda' % np.round(c, 3)
    if len(dolu) < .9 * sik: print('UYARI halka %s: %d/%d isin bosa gitti, merkez formun disinda' % (np.round(c, 3), sik - len(dolu), sik))
    med = np.median(dolu); R = np.array([med if r is None else min(r, tavan * med) for r in R])
    A = np.arange(sik + 1) * 2 * math.pi / sik; Rk = np.append(R, R[0])
    K = np.array([c + Rk[k] * (math.cos(A[k]) * u + math.sin(A[k]) * w) for k in range(sik + 1)])
    L = np.insert(np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1)), 0, 0); L /= L[-1]
    out = []
    for i in range(n):
        f = ((i - bas_i) / n) % 1.; a = esit * np.interp(f, L, A) + (1 - esit) * f * 2 * math.pi
        r = np.interp(a, A, Rk); out.append(c + r * (math.cos(a) * u + math.sin(a) * w))
    return out

def orta_halka(F, c, yon, bas, n=8, tavan=1.35, esit=.7):
    """Orta duzlemi (x=0) kesen halkanin +X yarisi: n+1 nokta, 0 = bas yonunde (sirt), n = karsisi (karin). Yatay govde, boyun, kuyruk.
    yon: govdenin gidis yonu (x'i 0). tavan: bacagin icine kacan isini keser.
    EN: the +X half of a ring that crosses x=0: n+1 points, 0 = towards bas (back), n = opposite (belly). tavan=1.35 stops rays running into a leg;
    on a wide flat section (shell, ray, flat fish) it cuts off the sides: raise it (9 = practically off)."""
    yon = V3(yon); yon = yon if np.cross(yon, bas)[0] > 0 else -yon; H = halka(F, c, yon, bas, 2 * n, esit=esit, tavan=tavan)[:n + 1]; H[0][0] = H[n][0] = 0; return H

class Kafes:
    """Adli noktalar + dortgenler. Ayni adla cagrilan nokta tektir."""
    def __init__(s, ayna=True): s.P = []; s.ad = {}; s.Y = []; s.dikis = set(); s.ayna = ayna
    def n(s, ad, p=None):
        if ad not in s.ad: s.ad[ad] = len(s.P); s.P.append(V3(p))
        elif p is not None: s.P[s.ad[ad]] = V3(p)
        return s.ad[ad]
    def p(s, i): return s.P[i]
    def yuz(s, *i): s.Y.append(tuple(i))
    def serit(s, A, B, kapali=True):
        """Iki esit halkayi dortgenle kopruler."""
        n = len(A); assert n == len(B)
        for k in range(n if kapali else n - 1): s.yuz(A[k], A[(k + 1) % n], B[(k + 1) % n], B[k])
    def hizala(s, A, H):
        """H halkasini A'ya en az buruk gelecek sekilde dondurur/cevirir. Burulmus boru bundan cikar."""
        a = np.array([s.P[i] for i in A]); a -= a.mean(0); n = len(H); h = np.array(H); m = h.mean(0); en = None
        for ters in (0, 1):
            for k in range(n):
                I = [(k - i if ters else k + i) % n for i in range(n)]; f = np.linalg.norm(h[I] - m - a, axis=1).sum()
                if en is None or f < en[0]: en = (f, I)
        return [H[i] for i in en[1]]
    def boru(s, bas, halkalar, on, hizala=False):
        """bas: var olan nokta numaralari; halkalar: nokta listeleri. Butun halkalarin numaralarini (bas dahil) dondurur."""
        A = bas; hep = [A]
        for j, H in enumerate(halkalar):
            if hizala: H = s.hizala(A, H)
            B = [s.n('%s_%d_%d' % (on, j, k), p) for k, p in enumerate(H)]; s.serit(A, B); A = B; hep.append(B)
        return hep
    def _izgara(s, G, a, b, F, on, yon, yarim):
        """Kenarlari dolu izgaranin icini doldurur (Coons), yon tarafindan bakip yuzeye oturtur."""
        q = lambda i, j: s.P[G[i][j]]; yon = bir(yon)
        for i in range(0 if yarim else 1, a):
            for j in range(1, b):
                u, v = i / a, j / b; r = (1 - v) * q(i, 0) + v * q(i, b)
                if i: r = r + (1 - u) * q(0, j) + u * q(a, j) - ((1 - u) * (1 - v) * q(0, 0) + u * (1 - v) * q(a, 0) + (1 - u) * v * q(0, b) + u * v * q(a, b))
                g = .1 * F.boy; h = F.isin(r + yon * g, -yon, 2 * g); r = h[0] if h else r
                if yarim and i == 0: r[0] = 0
                G[i][j] = s.n('%s_%d_%d' % (on, i, j), r)
        for i in range(a):
            for j in range(b): s.yuz(G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1])
        return G
    def kapak(s, H, F, on, yon, a=None):
        """Kapali halkanin ucunu dortgen izgarayla kapatir (nokta sayisi cift). yon: ucun baktigi yon."""
        n = len(H); assert n % 2 == 0, 'halka cift sayida nokta istiyor'; a = a or n // 4; b = n // 2 - a; G = [[None] * (b + 1) for _ in range(a + 1)]
        yol = [(i, 0) for i in range(a)] + [(a, j) for j in range(b)] + [(i, b) for i in range(a, 0, -1)] + [(0, j) for j in range(b, 0, -1)]
        for (i, j), x in zip(yol, H): G[i][j] = x
        return s._izgara(G, a, b, F, on, yon, False)
    def yarim_kapak(s, H, F, on, yon):
        """yarim_halka ucunu kapatir (tepe, dip). G[0] orta cizgi; G[sutun][sira]. Dikis cizmek icin izgarayi dondurur."""
        n = len(H) - 1; assert n % 4 == 0, 'yarim halka 4un kati aralik istiyor'; a = n // 4; b = n // 2; G = [[None] * (b + 1) for _ in range(a + 1)]
        yol = [(i, 0) for i in range(a)] + [(a, j) for j in range(b)] + [(i, b) for i in range(a, -1, -1)]
        for (i, j), x in zip(yol, H): G[i][j] = x
        return s._izgara(G, a, b, F, on, yon, True)
    def govde(s, R, delik=()):
        """Ust uste yarim halkalari dortgenle orer. delik: (halka no, ilk sutun) -> o halkanin iki yaninda 2x2 hucre bos kalir.
        Donen: her delik icin 8 noktalik kenar (uzvun kok halkasi; K.boru'ya bas olarak ver)."""
        bos = {(j, i) for k, c in delik for j in (k - 1, k) for i in (c, c + 1)}; hep = []
        for j in range(len(R) - 1):
            for i in range(len(R[j]) - 1):
                if (j, i) not in bos: s.yuz(R[j][i], R[j][i + 1], R[j + 1][i + 1], R[j + 1][i])
        for k, i in delik: a, b, c = R[k - 1], R[k], R[k + 1]; hep.append([a[i], a[i + 1], a[i + 2], b[i + 2], c[i + 2], c[i + 1], c[i], b[i]])
        return hep
    def otur_halka(s, kok, H):
        """Var olan halkanin noktalarini H'nin yerine tasir (sira kendiliginden eslenir)."""
        for i, p in zip(kok, s.hizala(kok, H)): s.P[i] = V3(p)
    def orta_uzuv(s, G, H, on, F, uc):
        """Orta duzlemdeki uzuv (kuyruk). G: govde ucundaki yarim_kapak izgarasi (8 aralikli); H: orta_halka(..., n=4) listesi, ilki kok. Donen: halkalar."""
        for j in (1, 2): s.Y.remove((G[0][j], G[1][j], G[1][j + 1], G[0][j + 1]))
        A = [G[0][1], G[1][1], G[1][2], G[1][3], G[0][3]]; hep = [A]
        for i, p in zip(A, H[0]): s.P[i] = V3(p)
        for j, h in enumerate(H[1:]): B = [s.n('%s_%d_%d' % (on, j, m), p) for m, p in enumerate(h)]; s.serit(A, B, kapali=False); A = B; hep.append(B)
        s.yarim_kapak(A, F, on + '_uc', uc); return hep
    def dik(s, *yol):
        for a, b in zip(yol[:-1], yol[1:]): s.dikis.add(frozenset((a, b)))
    def nesne(s, ad):
        """Aynalanmis tam ag. Yuz yonu parca parca disa cevrilir."""
        bm = bmesh.new(); D = bm.verts.layers.int.new('kafes'); a = []; b = []; kul = {i for y in s.Y for i in y}
        for i, p in enumerate(s.P):
            if i not in kul: a.append(None); b.append(None); continue          # delik ortasi gibi yuzsuz nokta
            orta = s.ayna and abs(p[0]) < 1e-6; q = bm.verts.new((0. if orta else p[0], p[1], p[2])); q[D] = i; a.append(q)
            if orta or not s.ayna: b.append(q)
            else: q = bm.verts.new((-p[0], p[1], p[2])); q[D] = i; b.append(q)
        for y in s.Y:
            assert not (s.ayna and all(abs(s.P[i][0]) < 1e-6 for i in y)), 'butun noktalari x=0 olan yuz: ' + str([k for k, v in s.ad.items() if v in y])
            bm.faces.new([a[i] for i in y]); s.ayna and bm.faces.new([b[i] for i in reversed(y)])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
        for e in bm.edges:
            if frozenset(v[D] for v in e.verts) in s.dikis: e.seam = True
        var = {frozenset(v[D] for v in e.verts) for e in bm.edges}; yok = [tuple(k for k, v in s.ad.items() if v in d) for d in s.dikis if d not in var]
        if yok: print('UYARI: %d dikis kenari agda yok (noktalar komsu degil): %s' % (len(yok), yok[:6]))
        me = bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ad, me); bpy.context.scene.collection.objects.link(o); o['ayna'] = int(s.ayna)
        for f in me.polygons: f.use_smooth = True
        return o

def bol(o, ad):
    """Catmull-Clark ile bir kez bol; dikisler korunur."""
    y = o.copy(); y.data = o.data.copy(); y.name = ad; bpy.context.scene.collection.objects.link(y)
    m = y.modifiers.new('b', 'SUBSURF'); m.levels = 1; m.use_limit_surface = False; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(y.evaluated_get(bpy.context.evaluated_depsgraph_get())); y.modifiers.clear(); y.data = me; me.name = ad
    for f in me.polygons: f.use_smooth = True
    return y

def gevset(o, F, tur=24, guc=.5, telafi=3, uz=None, kilit=None, dar=None, kirisik=None):
    """Yuzeyde kayarak esitle (Relax): komsu ortalamasina teget kay, yuzeye otur. telafi: kirisin iceride kalan hacmini disa it.
    Bolge fonksiyonlari +X noktasi alir, ayna yariya kendiliginden uygulanir.
    dar(p)->True: parmaklari bitisik yer; uzaga bakma, yuzey yoksa oldugu gibi kal.
    kilit(p)->True olan noktalar kaymaz (yalniz oturur). x=0 noktalari duzlemde, acik kenar kendi uzerinde kalir.
    EN: relax on the surface (slide towards the neighbour average, snap back). dar/kilit/kirisik are region functions taking a +X point."""
    olc = F.olcek; uz = uz or .05 * olc; ayna = bool(o.get('ayna', 1)); bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); N = len(bm.verts)
    P = np.array([v.co[:] for v in bm.verts]); orta = (np.abs(P[:, 0]) < 1e-6) & ayna; acik = np.array([v.is_boundary for v in bm.verts]); kl = np.array([bool(kilit and kilit(p)) for p in P]); sagp = lambda p: V3(abs(p[0]) if ayna else p[0], p[1], p[2]); DR = [bool(dar and dar(sagp(p))) for p in P]
    E = np.array([[v.index for v in e.verts] for e in bm.edges]); ea = np.array([e.is_boundary for e in bm.edges]); Fc = [[v.index for v in f.verts] for f in bm.faces]
    Q = np.array([f for f in Fc if len(f) == 4]); T = np.array([f for f in Fc if len(f) == 3]).reshape(-1, 3)
    kul = ~(acik[E[:, 0]] | acik[E[:, 1]]) | ea            # acik kenar noktasi yalniz acik kenar komsusunu gorur
    yarim = E[(~acik[E[:, 0]]) & acik[E[:, 1]] & ~ea]; yarim2 = E[(acik[E[:, 0]]) & ~acik[E[:, 1]] & ~ea][:, ::-1]
    A = np.vstack([E[kul], E[kul][:, ::-1], yarim, yarim2])  # (alan, komsu)
    from mathutils.kdtree import KDTree
    kd = KDTree(N); [kd.insert(p, i) for i, p in enumerate(P)]; kd.balance(); ES = np.array([kd.find((-p[0], p[1], p[2]))[1] for p in P])
    sag = (P[:, 0] >= -1e-6) | (not ayna); AY = np.array([-1., 1., 1.])
    def esle():                                          # +X yarisi esas, oteki yari onun aynasi
        P[~sag] = P[ES[~sag]] * AY; P[orta, 0] = 0
    def yerel():                                         # noktanin gidebilecegi en uzak yer: komsu kenar boyunun %60'i (dar yerde komsuya kacmasin)
        l = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1); t = np.bincount(E[:, 0], l, N) + np.bincount(E[:, 1], l, N); return np.clip(.6 * t / np.bincount(E.ravel(), minlength=N), .003 * olc, uz)
    def normal():
        n = np.zeros((N, 3))
        for X in ((Q,) if not len(T) else (Q, T)):
            f = np.cross(P[X[:, 2]] - P[X[:, 0]], (P[X[:, 3]] - P[X[:, 1]]) if X.shape[1] == 4 else (P[X[:, 1]] - P[X[:, 0]]) * -1)
            for k in range(X.shape[1]): np.add.at(n, X[:, k], f)
        n[orta, 0] = 0; return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)
    def otur():
        n = normal(); u = yerel()
        for i in np.flatnonzero(sag):
            for c in ((1,) if DR[i] else (1, 2.5, 6)):                            # once yakin ara; bulunmazsa genislet
                q = F.oturt(P[i], n[i], min(uz, c * u[i]))
                if q is not P[i] and np.abs(q - P[i]).sum() > 0: break
            P[i] = q
        esle()
    otur()
    for t in range(tur):
        L = P[A[:, 1]] - P[A[:, 0]]; w = np.linalg.norm(L, axis=1) ** .5      # uzun kenar daha cok ceker: boylar esitlenir
        d = np.zeros((N, 3)); np.add.at(d, A[:, 0], L * w[:, None]); s = np.bincount(A[:, 0], w, N); d /= np.maximum(s, 1e-9)[:, None]
        n = normal(); d -= (d * n).sum(1, keepdims=True) * n; d[kl] = 0; d[orta, 0] = 0; P += guc * d
        if t % 3 == 2 or t == tur - 1: otur()
    kom = [[] for _ in range(N)]; [(kom[a].append(b)) for a, b in A]
    bm.faces.index_update(); cift = [(e.link_faces[0].index, e.link_faces[1].index) for e in bm.edges if len(e.link_faces) == 2]
    for _ in range(12 if tur else 0):                                          # dugum coz: ters ya da katlanmis yuzun noktalarini yerel yumusat
        kotu = set(); n = normal()
        for f in Fc:
            q = P[f]; m = q.mean(0); nn = np.cross(q[2] - q[0], q[-1] - q[1])
            if len(f) == 4 and (np.cross(q[1] - q[0], q[2] - q[0]) @ np.cross(q[2] - q[0], q[3] - q[0]) <= 0 or min(nn @ n[i] for i in f) <= 0): kotu.update(f)
            elif not all(DR[i] for i in f) and F.yakin(m)[1] @ nn < 0: kotu.update(f)
        kotu = [i for i in kotu if sag[i] and not kl[i]]
        if not kotu: break
        gen = set(kotu) | {k for i in kotu for k in kom[i] if sag[k] and not kl[k]}
        for _k in range(3):
            Y = P.copy()
            for i in gen: Y[i] = .4 * P[i] + .6 * P[kom[i]].mean(0) if kom[i] else P[i]
            P[:] = Y; esle()
        n = normal(); u = yerel()
        for i in gen: P[i] = F.oturt(P[i], n[i], u[i])
        esle()
    n = normal()
    for _ in range(telafi):                                                   # yuz ortasi formun icinde kaliyorsa noktalarini disa it
        g = np.zeros(N); c = np.zeros(N)
        for X in ((Q,) if not len(T) else (Q, T)):
            for f in X:
                m = P[f].mean(0); nn = bir(n[f].sum(0)); q = F.oturt(m, nn, uz); e = float(np.clip((q - m) @ nn, -.004 * olc, .004 * olc))
                g[f] += e; c[f] += 1
        g[acik] = 0; P += (n * (.45 * g / np.maximum(c, 1))[:, None]); esle()      # acik agiz sismesin
    for _ in range(25 if kirisik else 0):                                          # burusuk yer (koltuk alti gibi dar kivrim): yuzeye geri cekmeden yumusat
        nf = np.array([bir(np.cross(P[f[2]] - P[f[0]], P[f[-1]] - P[f[1]])) for f in Fc]); kotu = set()
        for i, j in cift:
            if nf[i] @ nf[j] < .45 and not DR[Fc[i][0]]: kotu.update(Fc[i]); kotu.update(Fc[j])
        kotu = [i for i in kotu if sag[i] and not acik[i] and kirisik(P[i])]
        if not kotu: break
        Y = P.copy()
        for i in kotu: Y[i] = .5 * P[i] + .5 * P[kom[i]].mean(0)
        P[:] = Y; esle()
    for v, p in zip(bm.verts, P): v.co = p
    bm.to_mesh(o.data); bm.free(); o.data.update(); return o

def surumler(lod0, lod1, F, tur=24, dar=None, kirisik=None, kilit=None, uz=None):
    """Yakin surumu gevset; uzak surum onun kafes noktalarini alir (ayni dagilim, tasinabilir UV), sonra bir kez daha oturur.
    Bu oturtma bir yuzu yeni ters ya da katlanmis yaparsa (ince parcada karsi yuze atlama) daha kisa oturtma uzakliklari da denenir, en az hatalisi kalir.
    EN: relax lod0; lod1 (the cage) takes its vertex positions, then snaps once more. If that snap newly turns or folds a face (a jump through a
    thin part), shorter snap distances are tried too and the result with the fewest faults is kept."""
    gevset(lod0, F, tur=tur, uz=uz, dar=dar, kirisik=kirisik, kilit=kilit); n1 = len(lod1.data.vertices)
    for i in range(n1): lod1.data.vertices[i].co = lod0.data.vertices[i].co
    A = [v.co.copy() for v in lod1.data.vertices]; once = _hata(lod1, F, dar)[0]
    def dene(sinir):
        for v, p in zip(lod1.data.vertices, A): v.co = p
        gevset(lod1, F, tur=0, telafi=2, uz=sinir * F.olcek, dar=dar, kirisik=kirisik)
        K, puan = _hata(lod1, F, dar); return puan, [v.co.copy() for v in lod1.data.vertices], K - once
    en = dene(.03); secilen = .03
    if en[2]:
        for sinir in (.015, .008):
            x = dene(sinir)
            if x[0] < en[0]: en, secilen = x, sinir
    for v, p in zip(lod1.data.vertices, en[1]): v.co = p
    lod1.data.update()
    if secilen != .03: print('   uzak surum: oturtma uzakligi kisaltildi (%g), ince parcada atlama / far version: shorter snap distance used, it jumped through a thin part' % secilen)
    return lod0, lod1

def _hata(o, F, dar=None):
    """(ters ve katlanmis yuzler, bunlarin sayisi + ice kirisik kenar sayisi); dar bolgesi sayilmaz."""
    me = o.data; P = np.array([v.co[:] for v in me.vertices]); Y = [list(p.vertices) for p in me.polygons]; ayna = bool(o.get('ayna', 1)); ek = {}; K = set(); N = []; M = []; atla = []
    for k, f in enumerate(Y):
        for i, j in zip(f, f[1:] + f[:1]): ek.setdefault((min(i, j), max(i, j)), []).append(k)
        q = P[f]; m = q.mean(0); n = np.cross(q[2] - q[0], q[-1] - q[1]); N.append(n / max(np.linalg.norm(n), 1e-12)); M.append(m)
        atla.append(bool(dar and dar(V3(abs(m[0]) if ayna else m[0], m[1], m[2]))))
        if atla[k]: continue
        if F.yakin(m)[1] @ n < 0: K.add((k, 'ters'))
        if len(f) == 4 and np.cross(q[1] - q[0], q[2] - q[0]) @ np.cross(q[2] - q[0], q[3] - q[0]) < 0: K.add((k, 'kat'))
    kir = sum(1 for v in ek.values() if len(v) == 2 and not (atla[v[0]] or atla[v[1]]) and N[v[0]] @ N[v[1]] < .3 and (M[v[1]] - M[v[0]]) @ N[v[0]] > 0)
    return K, len(K) + kir

def denetle(o, F, ad='', dar=None, sinir=None, acik=False):
    """Olculer + sorun listesi. sinir: formdan izinli uzaklik, mm (varsayilan boyun binde 4'u). acik=True: agin bilerek acik agzi var (kesik boyun). Katlanma ve ters yuz gorunce YERI yazar: oraya yakindan bak.
    EN: prints measurements and returns a list of problems. sinir: allowed distance from the form in mm; acik=True: the mesh has an opening on purpose."""
    ayna = bool(o.get('ayna', 1)); sinir = sinir or 8 * F.olcek; sagda = lambda x: x > 0 or not ayna
    bm = bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); q = sum(len(f.verts) == 4 for f in bm.faces); S = []
    ucg = sum(len(f.verts) - 2 for f in bm.faces); val = {}
    for v in bm.verts:
        if not v.is_boundary: val[len(v.link_edges)] = val.get(len(v.link_edges), 0) + 1
    fark = np.array([F.yakin(f.calc_center_median())[2] for f in bm.faces]) * 1000
    yer = lambda f: tuple(round(c, 3) for c in f.calc_center_median()); kot = [yer(list(bm.faces)[i]) for i in np.argsort(-fark)[:40] if fark[i] > .6 * sinir and sagda(yer(list(bm.faces)[i])[0])][:5]
    drf = np.array([bool(dar and dar(V3(abs(f.calc_center_median().x) if ayna else f.calc_center_median().x, *f.calc_center_median()[1:]))) for f in bm.faces]); fark = np.where(drf, 0, fark)
    ters = [f for f in bm.faces if not drf[f.index] and F.yakin(f.calc_center_median())[1] @ V3(f.normal) < 0]
    P = np.array([v.co[:] for v in bm.verts])
    from mathutils.kdtree import KDTree
    kd = KDTree(len(P)); [kd.insert(p, i) for i, p in enumerate(P)]; kd.balance(); sim = max(kd.find((-p[0], p[1], p[2]))[2] for p in P) * 1000 if ayna else 0
    buk = 0; oran = []; bky = []
    for f in bm.faces:
        if len(f.verts) == 4:
            a, b, c, d = [v.co for v in f.verts]; n1 = (b - a).cross(c - a); n2 = (c - a).cross(d - a)
            if n1.length > 0 and n2.length > 0 and n1.normalized().dot(n2.normalized()) < 0: buk += 1; bky.append(yer(f))
        L = [e.calc_length() for e in f.edges]; oran.append(max(L) / max(min(L), 1e-9))
    oran = np.array(oran); nm = sum(not e.is_manifold and not e.is_boundary for e in bm.edges)
    print('== %s  yuz %d  UCGEN %d  dortgen %%%.1f  acik kenar %d' % (ad or o.name, len(bm.faces), ucg, 100 * q / len(bm.faces), sum(e.is_boundary for e in bm.edges)))
    print('   kutuplar %s | fark ort %.2f  %%95 %.2f  en cok %.2f mm | en/boy ort %.2f en cok %.1f | simetri %.3f mm' % (dict(sorted(val.items())), fark.mean(), np.percentile(fark, 95), fark.max(), oran.mean(), oran.max(), sim))
    kir = [e for e in bm.edges if len(e.link_faces) == 2 and not any(drf[f.index] for f in e.link_faces) and e.link_faces[0].normal.dot(e.link_faces[1].normal) < .3 and (e.link_faces[1].calc_center_median() - e.link_faces[0].calc_center_median()).dot(e.link_faces[0].normal) > 0]   # yalniz ice katlanan; dort kenarli parmagin dis kosesi kirisik degil
    if kir: ky = [yer(e.link_faces[0]) for e in kir if sagda(e.verts[0].co.x)]; S.append('%d kirisik kenar (72 dereceden keskin, ice) %s' % (len(kir), ky[:6]))
    bosta = sum(not v.link_faces for v in bm.verts)
    if bosta: S.append('%d nokta yuzsuz' % bosta)
    ack = sum(e.is_boundary for e in bm.edges)
    if ack and not acik: S.append('%d acik kenar: eksik yuz ya da x=0 olmayan orta nokta %s' % (ack, [tuple(round(c, 3) for c in (e.verts[0].co + e.verts[1].co) / 2) for e in bm.edges if e.is_boundary][:6]))
    if nm: S.append('%d manifold olmayan kenar' % nm)
    if ters: S.append('%d yuz forma ters bakiyor, %s' % (len(ters), [yer(f) for f in ters if sagda(f.calc_center_median().x)][:6]))
    if buk: S.append('%d dortgen katlanmis (90 dereceden cok) %s' % (buk, [b for b in bky if sagda(b[0])][:6]))
    if fark.max() > sinir: S.append('formdan %.1f mm uzaklasan yuz %s' % (fark.max(), kot))
    if any(k > 6 for k in val): S.append('6 dan cok kenarli kutup')
    print('   ' + ('SORUN YOK' if not S else 'SORUN: ' + ' | '.join(S))); bm.free(); return S
