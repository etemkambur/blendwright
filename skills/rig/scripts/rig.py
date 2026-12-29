# -*- coding: utf-8 -*-
"""Kodla rig: duz deform iskeleti, agirlik, ara kemik, IK, poz sinamasi, FBX. Karakter -Y'ye bakar, solu +X (.L), birim metre.

    arm = iskelet('Iskelet', K); S = iskelet_denetle(arm, o, insan=True)
    ad, W = agirla(o, arm, ayri=[KOL, BACAK], orta=[('UpperLeg', 'Hips', .13, .2)], yarim=dict(ust=UST, guc=guc, ek=[...]), tam=[...]); giydir(lod1, arm, ad, W, o)
    S += sina(o, arm, POZ, EK, YON); poz_sayfasi(G, o, arm, POZ, satirlar, 'ozet')
    L = kontrol(arm, U); S += ik_denetle(o, arm, L)
    fbx(yol, arm, [o, lod1]); unity_kontrol(yol, o, fbx_yolu, kareler)                       # tek hareket
    fbx(yol, arm, [o, lod1], klipler=['Bekle', 'Kacin']); unity_kontrol(yol, o, fbx_yolu, {'Bekle': [0, 30], 'Kacin': [0, 10, 20]})     # cok hareket, tek dosya
iskelet() en alta 'Root' kemigini koyar: karakter yer degistirince (kacinma, atilma) onu tasi, yerinde harekette dokunma.
Butun uzunluklar metredir ve 1,7 m'lik insana gore yazilmistir: baska boyda cagiran olcekler. Calisan ornek: ornek_govde.py, ornek_dortayak.py"""
import bpy, bmesh, math, os, re, json, numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
V3 = lambda *a: np.array(a if len(a) == 3 else a[0], float)
def bir(a): a = np.asarray(a, float); return a / max(np.linalg.norm(a), 1e-12)
ARA = re.compile(r'Half|Twist\d')                                                        # kisitin surdugu kemikler: ara (Half) ve burma (Twist1, Twist2)

def kok_ekle(arm):
    """En alta 'Root': yerde, donussuz, deri kemigi degil (cocugu deri oldugu icin FBX'e yine gider). Ebeveynsiz butun kemikler cocugu olur. Varsa dokunmaz; eski rig'e de uygulanir. blendwright:animation ayni kemigi bekler."""
    if 'Root' in arm.data.bones: return arm
    vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; arm.hide_set(False); arm.select_set(True); vl.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); e = arm.data.edit_bones; k = e.new('Root'); k.head = (0, 0, 0); k.tail = (0, .2, 0); k.use_deform = False
    for b in e:
        if b.parent is None and b != k: b.parent = k; b.use_connect = False
    bpy.ops.object.mode_set(mode='OBJECT'); return arm
def iskelet(ad, K, kok=True):
    """K: [(kemik, ebeveyn, bas, uc, bukulme yonu)]. Ad '.L' ile bitiyorsa .R esi kendiliginden kurulur. +X donusu kemigi bukulme yonune buker.
    kok: en alta Root eklenir (kok_ekle). K'ye Root yazma; ebeveynsiz kemik (Hips) ona baglanir."""
    a = bpy.data.armatures.new(ad); o = bpy.data.objects.new(ad, a); bpy.context.scene.collection.objects.link(o); vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; o.select_set(True); vl.objects.active = o; bpy.ops.object.mode_set(mode='EDIT')
    for t in (1, -1):
        for k, e, b, u, z in K:
            if t < 0 and not k.endswith('.L'): continue
            m = V3(t, 1, 1); es = lambda n: n[:-1] + 'R' if t < 0 and n and n.endswith('.L') else n
            x = a.edit_bones.new(es(k)); x.head = Vector(V3(b) * m); x.tail = Vector(V3(u) * m); x.align_roll(Vector(V3(z) * m))
            if e: p = a.edit_bones[es(e)]; x.parent = p; x.use_connect = (p.tail - x.head).length < 1e-5
    bpy.ops.object.mode_set(mode='OBJECT'); o.show_in_front = True; return kok_ekle(o) if kok else o

def oku(o, adlar):
    W = np.zeros((len(o.data.vertices), len(adlar))); g = {x.index: adlar.index(x.name) for x in o.vertex_groups if x.name in adlar}
    for v in o.data.vertices:
        for e in v.groups:
            if e.group in g: W[v.index, g[e.group]] = e.weight
    return W
def yaz(o, arm, adlar, W):
    o.vertex_groups.clear(); [o.modifiers.remove(m) for m in list(o.modifiers) if m.type == 'ARMATURE']
    for j, a in enumerate(adlar):
        g = o.vertex_groups.new(name=a)
        for i in np.flatnonzero(W[:, j] > 0): g.add([int(i)], float(W[i, j]), 'REPLACE')
    m = o.modifiers.new('Armature', 'ARMATURE'); m.object = arm; m.use_deform_preserve_volume = False; o.parent = arm      # Unity de hacim korumaz: sinama kapali yapilir
def isi(o, arm):
    """Blender'in otomatik agirligi (bone heat). Agirliksiz nokta kalirsa sayisini yazar."""
    vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; o.select_set(True); arm.select_set(True); vl.objects.active = arm; bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    ad = [b.name for b in arm.data.bones if b.use_deform]; W = oku(o, ad); n = int((W.sum(1) < 1e-4).sum()); print('isi: agirliksiz nokta', n)
    if n: print('   UYARI: isi yontemi tutmadi (cok parca, acik kenar, ic yuzey). agirla(..., vekil=.012) ile dene')
    return ad, W
def isi_vekil(o, arm, voksel=.012):
    """Isi yontemi tutmayan ag icin (ayri parcalar, acik kenar): voksel kopyaya agirlik ver, asil aga aktar. voksel: iki uzuv arasindaki bosluktan kucuk olsun."""
    v = o.copy(); v.data = o.data.copy(); bpy.context.scene.collection.objects.link(v); v.modifiers.clear(); v.vertex_groups.clear(); v.parent = None; bm = bmesh.new(); bm.from_mesh(v.data); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(v.data); bm.free()      # acik parca vokselde yok olur: once agzini kapat
    r = v.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voksel; bpy.context.view_layer.update()
    v.data = bpy.data.meshes.new_from_object(v.evaluated_get(bpy.context.evaluated_depsgraph_get())); v.modifiers.clear(); B = BVHTree.FromPolygons(nokta(v).tolist(), ucgen(v).tolist()); u = np.array([max(0., (Vector(p) - q).dot(n)) for p in nokta(o) for q, n, _, _ in [B.find_nearest(p)]]); print('vekil %d yuz, disinda kalan en uzak nokta %.0f mm' % (len(v.data.polygons), u.max() * 1000)); y = nokta(o)[u.argmax()]
    assert u[u > 3 * voksel].size < .01 * len(u), 'vekil ag bir parcayi kaybetti, yer %s: voksel kucult ya da parcaya kalinlik ver' % np.round(y, 3); ad, W = isi(v, arm); assert (W.sum(1) > 1e-4).mean() > .99, 'vekilde de tutmadi: voksel degistir (.6 ya da 1.5 kati)'; W = aktar(v, W, o); bpy.data.objects.remove(v); return ad, W
def aktar(kaynak, W, hedef):
    """Agirligi en yakin yuzeyden tasir (uzak surum, giysi, vekil ag). Iki nesne ayni yerde durmali."""
    P = nokta(kaynak); kaynak.data.calc_loop_triangles(); T = np.array([t.vertices[:] for t in kaynak.data.loop_triangles]); B = BVHTree.FromPolygons(P.tolist(), T.tolist()); R = np.zeros((len(hedef.data.vertices), W.shape[1]))
    for i, p in enumerate(nokta(hedef)):
        q, _, k, _ = B.find_nearest(p); a, b, c = P[T[k]]; n = np.cross(b - a, c - a); y = n @ n; q = np.array(q); u = np.clip([np.cross(c - b, q - b) @ n / y, np.cross(a - c, q - c) @ n / y, np.cross(b - a, q - a) @ n / y], 0, 1) if y > 1e-20 else np.ones(3) / 3; R[i] = u @ W[T[k]] / u.sum()
    return R
def nokta(o): P = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', P); return P.reshape(-1, 3)
def tasi_nokta(o, P): o.data.vertices.foreach_set('co', np.asarray(P, float).ravel()); o.data.update()
def ucgen(o): o.data.calc_loop_triangles(); return np.array([t.vertices[:] for t in o.data.loop_triangles])
def komsu(o): return np.array([e.vertices[:] for e in o.data.edges])
def yumusat(W, E, tekrar=5, k=.5, maske=None):
    n = len(W); der = np.bincount(E.ravel(), minlength=n).clip(1)[:, None]
    for _ in range(tekrar):
        T = np.zeros_like(W); np.add.at(T, E[:, 0], W[E[:, 1]]); np.add.at(T, E[:, 1], W[E[:, 0]]); Y = W + k * (T / der - W); W = Y if maske is None else W + np.asarray(maske, float)[:, None] * (Y - W)
    return W
def sinirla(W, en_cok=4, esik=.01):
    W = np.where(W < esik, 0, W); at = np.argsort(-W, 1)[:, en_cok:]; W = W.copy(); np.put_along_axis(W, at, 0, 1); return W / W.sum(1, keepdims=True).clip(1e-9)
def aynala(P, W, ad):
    """+X yarisi esas. Orta noktada iki yanin ortalamasi."""
    from mathutils.kdtree import KDTree
    kd = KDTree(len(P)); [kd.insert(p, i) for i, p in enumerate(P)]; kd.balance(); es = np.array([kd.find((-p[0], p[1], p[2]))[1] for p in P]); s = [ad.index(a[:-1] + {'L': 'R', 'R': 'L'}[a[-1]]) if a[-2:] in ('.L', '.R') else i for i, a in enumerate(ad)]
    W = W.copy(); W[P[:, 0] < -1e-5] = W[es[P[:, 0] < -1e-5]][:, s]; o = abs(P[:, 0]) <= 1e-5; W[o] = (W[o] + W[o][:, s]) / 2; return W
def denetle(P, W, ad, arm):
    n = (W > 0).sum(1); print('agirlik: agirliksiz %d | toplam sapma %.4f | en cok %d kemik | kemik basina nokta: %s' % ((n == 0).sum(), abs(W.sum(1) - 1).max(), n.max(), {a: int((W[:, i] > .5).sum()) for i, a in enumerate(ad) if not a.endswith('.R')}))
    b = [a for i, a in enumerate(ad) if not ARA.search(a) and not a.endswith('.R') and (W[:, [i] + [j for j, h in enumerate(ad) if ARA.sub('', h) == a and h != a]].sum(1) > .5).sum() < max(4, .002 * len(P))]
    if b: print('   UYARI: bolgesi neredeyse bos kemik %s: o yer komsu kemikle doner. Ag orada yoksa normal; govdedeyse agirla(govde=...)' % b)

def sifirla(arm):
    for b in arm.pose.bones: b.matrix_basis = Matrix()
    bpy.context.view_layer.update()
def don(arm, ad, der, eksen=None):
    """eksen None: kemigin kendi X'i (mentese). Yoksa armature uzayinda eksen; kemigin basi etrafinda doner."""
    b = arm.pose.bones[ad]
    if eksen is None: b.matrix_basis = b.matrix_basis @ Matrix.Rotation(math.radians(der), 4, 'X')
    elif isinstance(eksen, str): b.matrix_basis = b.matrix_basis @ Matrix.Rotation(math.radians(der), 4, 'Y')
    else: h = b.matrix.translation.copy(); b.matrix = Matrix.Translation(h) @ Matrix.Rotation(math.radians(der), 4, Vector(eksen)) @ Matrix.Translation(-h) @ b.matrix
    bpy.context.view_layer.update()
def al(o):
    d = bpy.context.evaluated_depsgraph_get(); e = o.evaluated_get(d); m = e.to_mesh(); P = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', P); e.to_mesh_clear(); return P.reshape(-1, 3)
def hacim(P, T): return float(np.einsum('ij,ij->i', P[T[:, 0]], np.cross(P[T[:, 1]], P[T[:, 2]])).sum() / 6)
def eksene(P, a, b):
    d = b - a; t = np.clip((P - a) @ d / (d @ d), 0, 1); return np.linalg.norm(P - a - t[:, None] * d, axis=1)
def incelme(P0, P1, arm, ust, alt, r):
    """Eklem kuresindeki noktalarin ekleme uzakligi, poz/durus orani. Yalniz bukulmenin DIS yuzu: ic yuz katlandigi icin zaten yaklasir. (en dusuk %5, ortalama)"""
    b, q = arm.data.bones[alt], arm.pose.bones[alt]; j, z = V3(b.head_local), V3(b.matrix_local.col[2][:3]); d0 = np.linalg.norm(P0 - j, axis=1); m = (d0 < r) & ((P0 - j) @ z < -.2 * d0); o = np.linalg.norm(P1[m] - V3(q.head), axis=1) / d0[m]; return np.percentile(o, 5), o.mean()
def sm(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def yuzeyden(P, E, kaynak, tavan=.25):
    """Kaynak noktalardan ag uzerinden uzaklik (m). Duz mesafe yaniltir: iki uyluk birbirine degecek kadar yakindir."""
    import heapq
    K = [[] for _ in P]; L = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1); [(K[a].append((b, l)), K[b].append((a, l))) for (a, b), l in zip(E.tolist(), L.tolist())]; D = np.full(len(P), 9.); D[kaynak] = 0; H = [(0., int(i)) for i in kaynak]
    while H:
        d, i = heapq.heappop(H)
        if d > D[i] or d > tavan: continue
        for j, l in K[i]:
            if d + l < D[j]: D[j] = d + l; heapq.heappush(H, (d + l, j))
    return D
def orta_ver(P, W, E, ad, uzuv, govde, gen, taban=0.):
    """Orta cizgi govdeye ait: uzuv agirligi ortada 0, yuzeyden 'gen' metre otede tam. Eksileni 'govde' kemigi alir. taban: ortada her uzva birakilan pay; iki bacak birden kalkinca (comelme) kasik sarkmasin diye."""
    k = taban + (1 - taban) * sm(yuzeyden(P, E, np.flatnonzero(abs(P[:, 0]) < 1e-5), gen * 1.5) / gen); W = W.copy(); j = [i for i, a in enumerate(ad) if a.split('.')[0] == uzuv]; e = (W[:, j] * (1 - k[:, None])).sum(1); W[:, j] *= k[:, None]; W[:, ad.index(govde)] += e; return W
def kasik_ac(P, orta, yuk, aralik=.006, cap=.075):
    """Uyluklari yapisik sculpt'ta kasik noktasi alcakta kalir. orta: kasik noktasi; onu 'yuk' kadar kaldirir, ic uyluklari ayirir. Bake'ten once yapilmali."""
    P = P.copy(); d = np.linalg.norm((P - orta) * V3(1.6, .8, 1), axis=1); w = 1 - sm(d / cap); o = abs(P[:, 0]) < 1e-5; P[:, 2] += yuk * w; m = ~o & (w > 0) & (P[:, 2] < orta[2] + yuk); P[m, 0] = np.sign(P[m, 0]) * np.maximum(abs(P[m, 0]), aralik * w[m] * np.clip((orta[2] + yuk - P[m, 2]) / .01, 0, 1)); return P
def ciftler(o):
    """Bir kenari paylasan ucgen ciftleri (ucgen(o) sirasinda)."""
    d = {}
    for i, t in enumerate(ucgen(o).tolist()):
        for a, b in ((0, 1), (1, 2), (2, 0)): d.setdefault((min(t[a], t[b]), max(t[a], t[b])), []).append(i)
    return np.array([v for v in d.values() if len(v) == 2])
def gerilme(P0, P1, T, C, E, orta, r=.13):
    """T: ucgenler (n,3), C: ciftler(o). Bolgede kenar uzamasi (%99) ve 100 dereceden keskin katlanan kenar sayisi."""
    m = np.linalg.norm(P0 - orta, axis=1) < r; e = E[m[E].all(1)]; L = lambda P: np.linalg.norm(P[e[:, 0]] - P[e[:, 1]], axis=1); n = np.cross(P1[T[:, 1]] - P1[T[:, 0]], P1[T[:, 2]] - P1[T[:, 0]]); n /= np.linalg.norm(n, axis=1, keepdims=True).clip(1e-12); c = C[m[T[C[:, 0]]].all(1) & m[T[C[:, 1]]].all(1)]; return np.percentile(L(P1) / L(P0), 99), int(((n[c[:, 0]] * n[c[:, 1]]).sum(1) < -.17).sum())
def yarim_kemik(arm, cocuklar):
    """Eklem basina bir ara kemik ('UpperArm.L' -> 'UpperArmHalf.L'): ayni yer, ayni ebeveyn, cocugun donusunun yarisi. Dogrusal deride incelme cos(aci/2) yerine cos(aci/4) olur.
    Blender'da Copy Rotation surer; Unity'de YarimKemik.cs surer (kisit FBX'e gitmez)."""
    vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; arm.select_set(True); vl.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); H = {}
    for c in cocuklar:
        k, y = (c.rsplit('.', 1) + [''])[:2]; n = k + 'Half' + ('.' + y if y else ''); e = arm.data.edit_bones; s = e[c]; h = e.new(n); h.head = s.head; h.tail = s.head + (s.tail - s.head) * .35; h.roll = s.roll; h.parent = s.parent; h.use_connect = False; H[c] = n
    bpy.ops.object.mode_set(mode='OBJECT')
    for c, n in H.items(): k = arm.pose.bones[n].constraints.new('COPY_ROTATION'); k.target = arm; k.subtarget = c; k.owner_space = k.target_space = 'LOCAL'; k.influence = .5
    return H
def yarim_pay(W, ad, H, ust, kat={}):
    """Var olan agirliktan ara kemigin payini cikarir: ebeveyn 1 -> ara 1 -> cocuk 1. ust: {'UpperArm': ['Shoulder', 'UpperChest', ...]} (govde kemikleri yan harfi almaz).
    kat: {'UpperArm': nokta basina 0-1}: ara kemigin gucu. Koltuk alti ve kasikta kisilir, yoksa o yuz disari sivrilir."""
    ad = list(ad); W = W.copy()
    for c, n in H.items():
        k, y = (c.rsplit('.', 1) + [''])[:2]; j = ad.index(c); u = [ad.index(x if x in ad else x + '.' + y) for x in ust[k]]; a, b = W[:, j].copy(), W[:, u].sum(1); T = a + b; t = a / T.clip(1e-9); yan = np.where(b > 0, np.clip(1 - 2 * t, 0, 1) * T / b.clip(1e-9), 0)
        g = kat.get(k, np.ones(len(W))); W[:, u] *= (g * yan + 1 - g)[:, None]; W[:, j] = g * np.clip(2 * t - 1, 0, 1) * T + (1 - g) * a; W = np.c_[W, g * (1 - abs(2 * t - 1)) * T]; ad.append(n)
    return ad, W
def burma_kemik(arm, kemik, n=2, bas=.08, son=.9):
    """Uzvun boyuna n burma kemigi ('LowerArm.L' -> 'LowerArmTwist1.L', 'LowerArmTwist2.L'): ayni eksen, cocugu; ucun (el) yalniz KENDI EKSENINDEKI donusunun k/(n+1) kadarini alir. Bukulme gecmez.
    kemik: {'LowerArm': 'Hand'}. Iki komsu kemik arasindaki fark aci/(n+1) oldugu icin kesit cos(aci/(2n+2)) kalir: 150 derecede n=0 .26, n=1 .79, n=2 .91.
    Blender'da Transformation kisiti (Swing + Y Twist) surer; Unity'de YarimKemik.cs. {uzuv: [burma kemikleri]} doner."""
    vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; arm.select_set(True); vl.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); H = {}; e = arm.data.edit_bones; U = {}
    for k, c in kemik.items():
        for y in [''] if k in e else ['.L', '.R']:
            s = e[k + y]; H[k + y] = []; U[k + y] = c if c in e else c + y
            for i in range(1, n + 1): h = e.new('%sTwist%d%s' % (k, i, y)); h.head = s.head + (s.tail - s.head) * (bas + (son - bas) * i / n); h.tail = h.head + (s.tail - s.head) * .2; h.roll = s.roll; h.parent = s; h.use_connect = False; H[k + y].append(h.name)
    bpy.ops.object.mode_set(mode='OBJECT')
    for u, B in H.items():
        for i, b in enumerate(B): k = arm.pose.bones[b].constraints.new('TRANSFORM'); k.target = arm; k.subtarget = U[u]; k.owner_space = k.target_space = 'LOCAL'; k.map_from = k.map_to = 'ROTATION'; k.from_rotation_mode = 'SWING_TWIST_Y'; k.from_min_y_rot, k.from_max_y_rot = -math.pi, math.pi; f = (i + 1) / (n + 1); k.to_min_y_rot, k.to_max_y_rot = -math.pi * f, math.pi * f; k.mix_mode_rot = 'REPLACE'
    return H
def burma_pay(P, W, ad, arm, H, bas=.08, son=.9, us=1.5, erit=.3):
    """Uzvun payini boyunca burma kemiklerine dagitir: 'bas'a kadar uzuv, 'son'dan sonra son burma kemigi. Oteki kemiklerin payina dokunmaz.
    us: 1 duz gecis; 1.5 burulma dirsekte yavas baslar (duz geciste on kolun ustunde kose cikiyor). erit: komsu kemiklerin payi birbirine karisir, kemik yerlerinde bogum kalmaz."""
    ad = list(ad); W = W.copy()
    for u, B in H.items():
        b = arm.data.bones[u]; h, v = V3(b.head_local), V3(b.tail_local) - V3(b.head_local); n = len(B); t = n * np.clip(((P - h) @ v / (v @ v) - bas) / (son - bas), 0, 1) ** us; e = np.minimum(erit, np.minimum(t, n - t)); j = ad.index(u); a = W[:, j].copy()
        K = np.mean([[np.clip(1 - abs(x - i), 0, 1) for i in range(n + 1)] for x in (t - e, t, t + e)], 0); W[:, j] = a * K[0]; W = np.c_[W, (a * K[1:]).T]; ad += B
    return ad, W
def yarim_sil(arm):
    """Eski ara ve burma kemiklerini siler; agirla iki kez cagrilabilsin."""
    if not any(ARA.search(b.name) for b in arm.data.bones): return
    vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; arm.select_set(True); vl.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); [arm.data.edit_bones.remove(b) for b in list(arm.data.edit_bones) if ARA.search(b.name)]; bpy.ops.object.mode_set(mode='OBJECT')
def yanlari_ayir(P, W, ad):
    """+X noktasi .R kemigi, -X noktasi .L kemigi alamaz."""
    W = W.copy(); W[np.ix_(P[:, 0] > 1e-5, [i for i, a in enumerate(ad) if a.endswith('.R')])] = 0; W[np.ix_(P[:, 0] < -1e-5, [i for i, a in enumerate(ad) if a.endswith('.L')])] = 0; return W / W.sum(1, keepdims=True).clip(1e-9)
def kontrol(arm, U):
    """Tutup cekme (IK) kemikleri. U: [(ust, alt, uc, kontrol adi, IK acik mi)], hepsi '.L'; '.R' kendiliginden. Kontrol kemigi uc kemigin yerinde, Root'un cocugu (Root yoksa ebeveynsiz); '<ad>Yon' dizin/dirsegin baktigi yer.
    Kontrol kemiginin 'IK' ozelligi 0-1: 0 iken uzuv elle (FK) doner. Deri kemigi degildir, FBX'e gitmez."""
    vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; arm.select_set(True); vl.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); e = arm.data.edit_bones; L = []
    for u in U:
        for y in ('.L', '.R'):
            a, b, c, k = (x + y for x in u[:4]); h = e.new(k); h.head, h.tail, h.roll = e[c].head, e[c].tail, e[c].roll; h.use_deform = False
            A, J, B = V3(e[a].head), V3(e[b].head), V3(e[b].tail); d = bir(B - A); o = (J - A) - d * ((J - A) @ d); assert np.linalg.norm(o) > .01 * np.linalg.norm(B - A), '%s dumduz: eklemi bukulme yonunun tersine biraz cek, yoksa IK yonu bilemez' % b; o = bir(o); p = e.new(u[3] + 'Yon' + y); p.head = Vector(J + o * np.linalg.norm(B - J)); p.tail = p.head + Vector((0, 0, .06)); p.use_deform = False; h.parent = p.parent = e.get('Root'); L.append((a, b, c, k, p.name, u[4]))
    bpy.ops.object.mode_set(mode='OBJECT'); g = arm.data.collections.new('Kontrol'); dr = arm.data.collections.new('Deri'); [(g if not b.use_deform else dr).assign(b) for b in arm.data.bones]
    for a, b, c, k, p, acik in L:
        Q = arm.pose.bones; Q[k]['IK'] = float(acik); Q[k].id_properties_ui('IK').update(min=0., max=1.); [setattr(Q[x].color, 'palette', 'THEME01') for x in (k, p)]
        i = Q[b].constraints.new('IK'); i.target = i.pole_target = arm; i.subtarget = k; i.pole_subtarget = p; i.chain_count = 2; i.use_stretch = False
        ust, alt = arm.data.bones[a], arm.data.bones[b]; n = (alt.tail_local - ust.head_local).cross(arm.data.bones[p].head_local - ust.head_local); pr = n.cross(ust.tail_local - ust.head_local); x = ust.matrix_local.to_3x3().col[0]; ac = x.angle(pr); i.pole_angle = -ac if x.cross(pr).angle(ust.tail_local - ust.head_local) < 1 else ac
        r = Q[c].constraints.new('COPY_ROTATION'); r.target = arm; r.subtarget = k
        for s in (i, r): f = s.driver_add('influence').driver; f.type = 'AVERAGE'; v = f.variables.new(); v.targets[0].id = arm; v.targets[0].data_path = 'pose.bones["%s"]["IK"]' % k
    bpy.context.view_layer.update(); return L

# ---- tek cagrida is
def kok_ad(a): return a.split('.')[0].rstrip('0123456789')
def maskele(P, W, ad, ayri):
    """Sizinti: sag nokta sol kemigi alamaz; 'ayri' gruplarindan (or. kol | bacak) yalniz agir basan kalir."""
    W = W.copy(); W[np.ix_(P[:, 0] > 1e-5, [i for i, a in enumerate(ad) if a.endswith('.R')])] = 0; W[np.ix_(P[:, 0] < -1e-5, [i for i, a in enumerate(ad) if a.endswith('.L')])] = 0
    G = [[i for i, a in enumerate(ad) if kok_ad(a) in g] for g in ayri]
    if len(G) > 1:
        T = np.stack([W[:, g].sum(1) for g in G], 1); b = T.argmax(1)
        for j, g in enumerate(G): W[np.ix_(b != j, g)] = 0
    s = W.sum(1); assert (s > 1e-6).all(), '%d nokta agirliksiz, ornek yer %s' % ((s <= 1e-6).sum(), np.round(P[s.argmin()], 3)); return W / s[:, None]
def uzuv_siniri(eklem, uc, r, gec, once=0.):
    """Uzuv payinin gecerli oldugu yer (+X yarisi yazilir): eklem-uc ekseninden r metreye kadar 1, r+gec'te 0; eklemin 'once' metre gerisinde biter."""
    a, b = V3(eklem), V3(uc); y = bir(b - a)
    def f(P): p = P.copy(); p[:, 0] = abs(p[:, 0]); return (1 - sm((eksene(p, a - y * once, b) - r) / gec)) * sm(((p - a) @ y + once) / gec + .5)
    return f
def omurga_payi(P, arm, zincir, gen=.5):
    """Govde kemikleri arasinda yuksekce (zincir boyunca) yumusak pay. gen: gecis, komsu kisa kemigin boyu kadar kati."""
    B = [arm.data.bones[a] for a in zincir]; W, kal = [], np.ones(len(P))
    for a, b in zip(B, B[1:]): y = bir(bir(V3(a.tail_local) - V3(a.head_local)) + bir(V3(b.tail_local) - V3(b.head_local))); c = sm(((P - V3(b.head_local)) @ y) / (gen * min(a.length, b.length)) + .5); W.append(kal * (1 - c)); kal = kal * c
    return np.stack(W + [kal], 1)
def govde_ver(P, W, ad, arm, zincir, sinir={}, gen=.5):
    """Tombul govde: uzvun govdeye yayilan payini keser (sinir: {'UpperArm': uzuv_siniri(...)}), govdenin tamamini zincir boyunca yeniden dagitir."""
    W = W.copy(); G = [ad.index(a) for a in zincir]; T = W[:, G].sum(1)
    for u, f in sinir.items(): j = [i for i, a in enumerate(ad) if kok_ad(a) == u]; k = f(P); T += (W[:, j] * (1 - k[:, None])).sum(1); W[:, j] *= k[:, None]
    W[:, G] = T[:, None] * omurga_payi(P, arm, zincir, gen); return W
def agirla(o, arm, ayri=(), orta=(), yum=3, yarim=None, tam=(), vekil=0, govde=None, burma=None):
    """Isi -> sizinti maskesi -> yumusat -> orta cizgi -> simetri -> ara kemik -> burma kemigi -> 'tam' bolgeler -> 4 kemik. (ad, W) doner.
    ayri: [{'UpperArm', 'LowerArm', ...}, {'UpperLeg', ...}] birbirine karismayacak uzuvlar (rakamsiz ad).
    orta: [(uzuv, govde kemigi, gecis, taban)] bacaklar arasi perdeyi onler, bkz. orta_ver.
    yarim: dict(ust={'UpperArm': [govde kemikleri]}, guc=f(P, E) -> {'UpperArm': 0-1}, son=4, ek=[(f(P) -> 0-1 maske, tur)]).
    tam: [(kemik, alan, f(P) -> 0-1)] kemigin payindan (1-f) kadarini 'alan'a verir. Topuk: ('LowerLeg', 'Foot', f); cene: ('Neck', 'Head', f).
    govde: dict(zincir=['Hips', 'Spine', 'Chest', 'Head'], sinir={'UpperArm': uzuv_siniri(...)}, gen=.5), bkz. govde_ver. Kol kalkinca karin ya da kafa surukleniyorsa.
    burma: dict(kemik={'LowerArm': 'Hand'}, n=2); istege bagli bas, son, us, erit (burma_pay). El burulunca bilek seker kagidi gibi incelmesin; verilmezse kemik eklenmez. bkz. burma_kemik.
    Elle duzeltme: donen W'yi degistir -> W = sinirla(yanlari_ayir(nokta(o), W, ad)) -> yaz(o, arm, ad, W) -> giydir."""
    yarim_sil(arm)
    P, E = nokta(o), komsu(o); assert o.matrix_world.is_identity and arm.matrix_world.is_identity, 'once konum/olcek uygula'
    ad, W = isi_vekil(o, arm, vekil) if vekil else isi(o, arm); m = maskele(P, W, ad, ayri); s = (W - m).clip(0).sum(1); print('sizinti temizlenen nokta %d, en cok %.2f' % ((s > .02).sum(), s.max())); w = yumusat(m, E, yum)
    for u, g, gen, taban in orta: w = yumusat(orta_ver(P, w, E, ad, u, g, gen, taban), E, 2)
    if govde: w = yumusat(govde_ver(P, w, ad, arm, **govde), E, 2)
    w = sinirla(aynala(P, sinirla(maskele(P, w, ad, ayri)), ad)); yan = lambda k: [''] if k in arm.data.bones else ['.L', '.R']
    if yarim:
        H = yarim_kemik(arm, [k + y for k in yarim['ust'] for y in yan(k)])
        for f, tur in yarim.get('ek', ()): w = yumusat(w, E, tur, maske=f(P))
        g = yarim.get('guc'); ad, w = yarim_pay(w, ad, H, yarim['ust'], g(P, E) if g else {}); w = yanlari_ayir(P, yumusat(w, E, yarim.get('son', 4)), ad)
    if burma: b_ = dict(burma); H = burma_kemik(arm, b_.pop('kemik'), b_.pop('n', 2)); ad, w = burma_pay(P, w, ad, arm, H, **b_)
    for k, al_, f in tam:
        for y in yan(k): b, a = ad.index(k + y), ad.index(al_ if al_ in ad else al_ + y); q = f(P); w[:, a] += w[:, b] * (1 - q); w[:, b] *= q
    w = sinirla(w); yaz(o, arm, ad, w); denetle(P, w, ad, arm); return ad, w
def giydir(hedef, arm, ad, W, kaynak):
    """Uzak surum ya da giysi: agirligi govdeden alir."""
    w = sinirla(yanlari_ayir(nokta(hedef), aktar(kaynak, W, hedef), ad)); yaz(hedef, arm, ad, w); return w
def rijit(o, arm, kemik):
    """Goz, dis, kask, silah: tek kemige %100."""
    yaz(o, arm, [kemik], np.ones((len(o.data.vertices), 1)))

INSAN = ['Hips', 'Spine', 'Head'] + [k + y for k in ('UpperArm', 'LowerArm', 'Hand', 'UpperLeg', 'LowerLeg', 'Foot') for y in ('.L', '.R')]
def iskelet_denetle(arm, o, insan=False, pay=.004):
    """Eklem etin icinde mi, tek kok mu, orta kemikler x=0'da mi, Unity Humanoid'in zorunlu kemikleri var mi."""
    P, T = nokta(o), ucgen(o); B = BVHTree.FromPolygons(P.tolist(), T.tolist()); S = []; K = [b for b in arm.data.bones if b.use_deform]
    for b in K:
        if b.name.endswith('.R'): continue
        q, n, _, u = B.find_nearest(b.head_local)
        if (b.head_local - q).dot(n) > pay: S.append('%s eklemi etin %.0f mm disinda %s' % (b.name, u * 1000, tuple(round(c, 3) for c in b.head_local)))
        if '.' not in b.name and max(abs(b.head_local.x), abs(b.tail_local.x)) > 1e-4: S.append('%s ortada degil' % b.name)
    k = [b.name for b in K if not b.parent or not b.parent.use_deform]                       # Root deri kemigi degildir
    if len(k) != 1: S.append('kok kemik tek degil: %s' % k)
    if insan: S += ['Humanoid icin %s yok' % a for a in INSAN if a not in arm.data.bones]
    print('iskelet: %d kemik | %s' % (len(K), 'SORUN YOK' if not S else 'SORUN: ' + ' | '.join(S))); return S

class Elle:
    """FK pozu icin: IK ve animasyon gecici kapanir (IK acikken elle donen kemik kipirdamaz)."""
    def __init__(s, arm): s.a = arm
    def __enter__(s):
        d = s.a.animation_data; s.e = d.action if d else None
        if s.e: d.action = None
        s.k = {b.name: b['IK'] for b in s.a.pose.bones if 'IK' in b.keys()}; [ik(s.a, k, 0) for k in s.k]
    def __exit__(s, *_):
        sifirla(s.a); [ik(s.a, k, v) for k, v in s.k.items()]
        if s.e: s.a.animation_data.action = s.e
def uzakta(P0, P1, arm, kat=4.):
    """Oynayan uzuvdan 'kat' yaricap uzaktaki noktalarin en cok kaymasi (m) ve yeri. Ayni yandaki sizintiyi yakalar: kol kalkinca karin, kafa.
    kat=4 olculdu (2026-12-23): sizintili yaratik boyun %4,3'u, onayli govde en cok %1,6, kopek %0,2. 3'te omuz yanindaki dogal deri kaymasi da takilir."""
    M = {b.name for b in arm.pose.bones if max(abs(b.matrix_basis[i][j] - (i == j)) for i in range(3) for j in range(4)) > 1e-5}; B = [b for b in arm.data.bones if b.use_deform and not ARA.search(b.name)]
    D = [b for b in B if b.name in M or any(p.name in M for p in b.parent_recursive)]; h = [b for b in B if b not in D]
    if not D or not h: return 0., None
    uz = {b: eksene(P0, V3(b.head_local), V3(b.tail_local)) for b in B}; u, k = np.min([uz[b] for b in D], axis=0), np.min([uz[b] for b in h], axis=0); r = 0
    for b in D:
        if b.name in M: a = V3(b.head_local); t = (P0 - a) @ bir(V3(b.tail_local) - a) / b.length; m = (u < k) & (t > .35) & (t < .9) & (uz[b] < b.length); r = max(r, np.median(uz[b][m]) if m.any() else .25 * b.length)
    q = np.where(u > kat * r, np.linalg.norm(P1 - P0, axis=1), 0); return q.max(), P0[q.argmax()]
def sina(o, arm, POZ, EK={}, YON={}, en_az=.8, en_cok_hacim=8., orta=.02, sizinti=.02):
    """Her pozu kurar, olcer. POZ: {ad: islev}. EK: {ad: (alt kemik, yaricap)} o eklemin dis yuzunde incelme. YON: {ad: (kemik, yon)} kemigin ucu o yone gitmeli.
    Sayilar poz TERS yone gidince de normal cikar: YON'u bos birakma. Tek yanli pozda oteki yan oynarsa sizinti vardir.
    sizinti: oynayan kemiklerden uzaktaki noktanin izinli kaymasi, boyun orani."""
    with Elle(arm): return _sina(o, arm, POZ, EK, YON, en_az, en_cok_hacim, orta, sizinti)
def _sina(o, arm, POZ, EK, YON, en_az, en_cok_hacim, orta, sizinti):
    sifirla(arm); P0, T = al(o), ucgen(o); V0 = hacim(P0, T); S = []; BOY = np.ptp(P0, axis=0).max()
    for ad, f in POZ.items():
        sifirla(arm); f(); P1 = al(o); h = 100 * (hacim(P1, T) / V0 - 1); L = 'hacim %+5.1f%%' % h; s = []
        if abs(h) > en_cok_hacim: s.append('hacim')
        if ad in EK: k, r = EK[ad]; a, b = incelme(P0, P1, arm, None, k, r); L += ' | incelme %.2f, ort %.2f' % (a, b); s += ['incelme'] if a < en_az else []
        oynar = [b.name for b in arm.pose.bones if max(abs(b.matrix_basis[i][j] - (i == j)) for i in range(3) for j in range(4)) > 1e-5]
        if oynar and all(a.endswith('.L') for a in oynar): n = int(((P0[:, 0] < -orta) & (np.linalg.norm(P1 - P0, axis=1) > .002)).sum()); s += ['oteki yanda %d nokta oynuyor' % n] if n else []
        q, yer = uzakta(P0, P1, arm); L += ' | uzakta %.0f mm' % (1000 * q); s += ['uzak yer surukleniyor %s' % (tuple(round(float(c), 2) for c in yer),)] if q > sizinti * BOY else []
        if ad in YON: k, y = YON[ad]; u = (V3(arm.pose.bones[k].tail) - V3(arm.data.bones[k].tail_local)) @ bir(y); s += ['TERS YONE gidiyor (%.3f)' % u] if u < .01 else []
        elif oynar: s.append('YON verilmemis, gozle bak')
        print('%-14s %s%s' % (ad, L, '' if not s else '   <-- ' + ', '.join(s)), flush=True); S += ['%s: %s' % (ad, x) for x in s if not x.startswith('YON')]
    sifirla(arm); return S
def tek_renk(px8='8'):
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'; h = sc.display.shading; h.light = 'STUDIO'; h.color_type = 'SINGLE'; h.single_color = (.75, .55, .42); h.show_cavity = True; sc.display.render_aa = px8
def poz_sayfasi(G, o, arm, POZ, satirlar, ad):
    """satirlar: [[(poz, (yon, hedef, genislik)), ...], ...]. G: blendwright:retopology'deki Goruntu. Animasyon bagliyken IK'ya dokunmaz: poz islevi sc.frame_set olabilir."""
    tek_renk(); G.yalniz(o); T = []; e = Elle(arm) if not (arm.animation_data and arm.animation_data.action) else None; e and e.__enter__()
    for r in satirlar:
        t = []
        for p, kd in r: sifirla(arm); POZ[p](); G.kadraj['_'] = kd; G.bak('_'); t.append(G.cek())
        T.append(t)
    e.__exit__() if e else sifirla(arm)
    G.yaz(T, ad)

def ik(arm, ad, v): arm.pose.bones[ad]['IK'] = float(v); arm.update_tag(); bpy.context.view_layer.update()
def it(arm, ad, d): b = arm.pose.bones[ad]; b.matrix = Matrix.Translation(Vector(d)) @ b.matrix; bpy.context.view_layer.update()
def ik_denetle(o, arm, L):
    """L: kontrol()'un dondurdugu. IK acilinca durus bozulmamali; uc koke yaklasinca orta eklem yon kemigine dogru cikmali."""
    sifirla(arm); eski = {k: arm.pose.bones[k]['IK'] for _, _, _, k, _, _ in L}; [ik(arm, k, 0) for k in eski]; P0 = al(o); S = []; Q = arm.pose.bones; [ik(arm, k, 1) for k in eski]; s = 1000 * np.linalg.norm(al(o) - P0, axis=1).max()
    if s > 1: S.append('IK acilinca durus %.1f mm bozuluyor' % s)
    for a, b, c, k, p, _ in L:
        A, J, B = V3(Q[a].head), V3(Q[b].head), V3(Q[c].head); it(arm, k, .3 * (A - B)); u = (V3(Q[b].head) - J) @ bir(V3(Q[p].head) - J)
        if u < .02 * np.linalg.norm(B - A): S.append('%s bukulunce %s ters yone gidiyor' % (k, b))
        sifirla(arm)
    [ik(arm, k, v) for k, v in eski.items()]; print('IK: durusta sapma %.3f mm | %s' % (s, 'SORUN YOK' if not S else 'SORUN: ' + ' | '.join(S))); return S

def anahtarla(arm, kare):
    """Butun kemiklere anahtar; ara ve burma kemigi haric (onlari kisit surer). Konum, ebeveynine yapisik olmayan her kemikte: Hips Root'un cocugudur, konumu yazilmazsa comelme sessizce kaybolur."""
    for b in arm.pose.bones:
        if ARA.search(b.name): continue
        b.rotation_mode = 'QUATERNION'; b.keyframe_insert('rotation_quaternion', frame=kare)
        if 'IK' in b.keys(): b.keyframe_insert('["IK"]', frame=kare)
        if not b.bone.use_connect: b.keyframe_insert('location', frame=kare)
def animasyon(arm, ad, KARE, fps=30, dongu=False):
    """KARE: {kare: islev}. Her karede sifirdan (IK dahil) poz kurar ve anahtarlar. Action doner; ayni adla yeniden cagrilinca eskisinin yerine gecer. dongu: Unity'de tekrar etsin (ilk ve son poz ayni olmali)."""
    sc = bpy.context.scene; e = bpy.data.actions.get(ad)
    if e: bpy.data.actions.remove(e)
    act = bpy.data.actions.new(ad); act.use_fake_user = True; act.use_cyclic = dongu      # sahte kullanici: ikinci hareket baglaninca ilki kayitta silinmesin
    arm.animation_data_create(); arm.animation_data.action = act; sc.render.fps = fps; sc.frame_start, sc.frame_end = min(KARE), max(KARE)
    B = {b.name: b['IK'] for b in arm.pose.bones if 'IK' in b.keys()}
    for k, f in KARE.items(): sc.frame_set(k); sifirla(arm); [ik(arm, a, v) for a, v in B.items()]; f(); anahtarla(arm, k)
    return act
def bagla(arm, act):
    """Action'i slotuyla baglar; slot bossa hareket gorunmez."""
    d = arm.animation_data_create(); d.action = act
    if act and d.action_slot is None and len(act.slots): d.action_slot = act.slots[0]
def ilerler(act):
    """Hareket karakteri yatayda tasiyor ya da donduruyor mu (Root anahtarlarindan)."""
    if 'kok' in act: return bool(act['kok'])
    from bpy_extras import anim_utils
    for s in act.slots:
        cb = anim_utils.action_get_channelbag_for_slot(act, s)
        for fc in cb.fcurves if cb else ():
            v = [k.co[1] for k in fc.keyframe_points]
            if v and max(v) - min(v) > 1e-4 and (fc.data_path == 'pose.bones["Root"].location' and fc.array_index < 2 or fc.data_path == 'pose.bones["Root"].rotation_quaternion'): return True
    return False
def fbx(yol, arm, O, anim=True, klipler=None):
    """Unity icin: deri kemikleri ve Root, kisitlar pisirilmis, 1 birim = 1 m.
    klipler: hareket adlari ya da 'hepsi'. Her biri kendi adi ve kendi boyuyla ayri klip olur; yanina <ad>.json yazilir (blendwright:animation'daki KlipAyar.cs okur: dongu, kok hareketi). Verilmezse yalniz bagli hareket, sahne araligi kadar gider."""
    sc = bpy.context.scene; [x.select_set(False) for x in sc.objects]; [(setattr(x, 'hide_viewport', False), x.hide_set(False), x.select_set(True)) for x in (arm, *O)]; bpy.context.view_layer.objects.active = arm; ek = {}; d = arm.animation_data_create() if klipler or arm.animation_data else None; bagli = d.action if d else None
    if klipler:
        E = list(bpy.data.actions) if klipler == 'hepsi' else [a if hasattr(a, 'slots') else bpy.data.actions[a] for a in klipler]; assert E, 'hareket yok'; sus = [(t, t.mute) for t in d.nla_tracks]; [setattr(t, 'mute', True) for t, _ in sus]; d.action = None; sifirla(arm); Z = []
        for a in E:
            z = d.nla_tracks.new(); Z.append(z); z.name = a.name; s = z.strips.new(a.name, int(a.frame_range[0]), a); s.name = a.name; s.extrapolation = 'NOTHING'      # Unity'deki klip adi serit adidir
            if s.action_slot is None: s.action_slot = a.slots[0]
            assert s.name == a.name and abs((s.frame_end - s.frame_start) - (a.frame_range[1] - a.frame_range[0])) < .01, '%s: serit boyu ya da adi yanlis' % a.name
        ek = dict(bake_anim_use_all_bones=True, bake_anim_force_startend_keying=True)
    elif anim and len(bpy.data.actions) > 1: print("   NOT: %d hareket var, yalniz '%s' gidiyor. Hepsi icin klipler='hepsi'" % (len(bpy.data.actions), bagli.name if bagli else '-'))
    bpy.ops.export_scene.fbx(filepath=yol, use_selection=True, object_types={'ARMATURE', 'MESH'}, apply_scale_options='FBX_SCALE_UNITS', axis_forward='-Z', axis_up='Y', use_armature_deform_only=True, add_leaf_bones=False, mesh_smooth_type='OFF', bake_anim=bool(anim or klipler), bake_anim_use_all_actions=False, bake_anim_use_nla_strips=bool(klipler), bake_anim_simplify_factor=0., **ek); print('fbx', yol, os.path.getsize(yol) // 1024, 'KB', *(['| %d klip:' % len(E), ', '.join(a.name for a in E)] if klipler else []))
    if klipler:
        json.dump({'fbx': os.path.basename(yol), 'klipler': [dict(ad=a.name, dongu=bool(a.use_cyclic), kok=ilerler(a), kare=int(a.frame_range[1] - a.frame_range[0]), fps=sc.render.fps) for a in E]}, open(os.path.splitext(yol)[0] + '.json', 'w'), indent=1)
        [d.nla_tracks.remove(z) for z in Z]; [setattr(t, 'mute', m) for t, m in sus]; bagla(arm, bagli)
def unity_kontrol(yol, o, fbx_yolu, kareler, insan=False, normal=None):
    """unity_dene.py'nin okuyacagi olcu dosyasi: her karede her noktanin yeri. kareler: [kare] (bagli hareket) ya da {hareket adi: [kare]} (cok klipli dosya). normal: isik yonu de olculecek nokta numaralari (cok klipli dosyada)."""
    sc = bpy.context.scene; ol = lambda: [round(float(x), 5) for x in al(o).ravel()]; J = {'fbx': os.path.basename(fbx_yolu), 'ag': o.name, 'insan': bool(insan), 'fps': sc.render.fps}
    if isinstance(kareler, dict):
        arm = next(m.object for m in o.modifiers if m.type == 'ARMATURE'); d = arm.animation_data; e = d.action; f0 = sc.frame_current; d.action = None
        with Elle(arm): sifirla(arm); J['durus'] = ol()
        J['klipler'] = []
        if normal is not None: J['bolge'] = [int(i) for i in normal]
        def nr(): m = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; return [round(float(x), 4) for i in normal for x in m.vertices[int(i)].normal]
        for ad, K in kareler.items():
            a = bpy.data.actions[ad]; bagla(arm, a); k_ = dict(ad=ad, bas=int(a.frame_range[0]), ilerler=ilerler(a), kare=list(K), kok=[], P=[])
            for k in K: sc.frame_set(k); k_['P'].append(ol()); normal is not None and k_.setdefault('N', []).append(nr()); k_['kok'] += [round(float(x), 5) for x in arm.pose.bones['Root'].matrix.translation] if 'Root' in arm.pose.bones else [0., 0., 0.]
            J['klipler'].append(k_)
        bagla(arm, e); sc.frame_set(f0)
    else:
        J['kare'] = list(kareler); J['P'] = []
        for k in kareler: sc.frame_set(k); J['P'].append(ol())
    json.dump(J, open(yol, 'w'))
