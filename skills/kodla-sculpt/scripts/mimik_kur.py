# -*- coding: utf-8 -*-
"""mimik.py'nin Blender yani: dosyayi acar, agzi yarar, agiz ici/dis/dil ekler, anahtarlari ve duzelticileri kurar, kaydeder."""
import bpy, os, json, time, numpy as np
from mimik import *
import mimik_isaret as isaret
oku3 = lambda c, n, t=np.float32, k=3, ad='co': (lambda a: (c.foreach_get(ad, a), a.reshape(-1, k) if k > 1 else a)[1])(np.empty(n * k, t))
def dunya(o): M = np.array(o.matrix_world); return oku3(o.data.vertices, len(o.data.vertices)).astype(float) @ M[:3, :3].T + M[:3, 3]
def ag(ad, V, F, renk, puruz=.35):
    m = bpy.data.meshes.new(ad); m.from_pydata(np.asarray(V).tolist(), [], [tuple(map(int, f)) for f in F]); m.polygons.foreach_set('use_smooth', np.ones(len(m.polygons), bool)); a = m.color_attributes.new('Renk', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[renk, np.ones(len(V))].astype(np.float32).ravel())
    t = bpy.data.materials.new(ad); t.use_nodes = True; b = next(x for x in t.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = puruz; c = t.node_tree.nodes.new('ShaderNodeVertexColor'); c.layer_name = 'Renk'; t.node_tree.links.new(c.outputs[0], b.inputs['Base Color']); m.materials.append(t)
    o = bpy.data.objects.new(ad, m); bpy.context.scene.collection.objects.link(o); return o
def dis_sirasi(ust, on, zo, x0, geri=0.):
    """basit dis sirasi ve dis eti; on: kesici dislerin on yuzu"""
    en = [.074, .057, .066, .061, .060, .088, .082] if ust else [.047, .052, .060, .061, .062, .092, .086]; boy = [.088, .078, .088, .070, .066, .060, .055] if ust else [.074, .076, .084, .070, .064, .056, .052]; sg = 1 if ust else -1; kenar = zo + (-.010 if ust else -.016); V, F, C = [], [], []
    th = np.linspace(0, 1.45, 400); K = np.c_[(.245 - geri * .6) * np.sin(th), (.40 - geri) * (1 - np.cos(th))]; uz = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]
    if not ust: en, boy = en[:4], boy[:4]                                                     # alt sira kisa: karsi yanin azilari 3/4'te ust uste binip dik cubuk gibi gorunuyordu
    dus = lambda o: 0. if ust else .075 * np.clip(o / .20, 0, 1.2) ** 1.3                       # arkaya dogru alcalir
    a, b = np.meshgrid(np.linspace(-np.pi / 2, np.pi / 2, 17), np.linspace(-np.pi, np.pi, 28, endpoint=False), indexing='ij'); us = lambda x, e: np.sign(x) * np.abs(x) ** e; bx, by, bz = us(np.cos(a), .50) * us(np.cos(b), .75), us(np.cos(a), .50) * np.sin(b), us(np.sin(a), .60); m, k = a.shape; I = np.arange(m * k).reshape(m, k); Q = np.stack([I[:-1], np.roll(I, -1, 1)[:-1], np.roll(I, -1, 1)[1:], I[1:]], -1).reshape(-1, 4); yer = .0
    for e, h in zip(en, boy):
        o = yer + e / 2; yer += e * .985; p = np.array([np.interp(o, uz, K[:, j]) for j in (0, 1)]); q = np.array([np.interp(o + .01, uz, K[:, j]) for j in (0, 1)]) - np.array([np.interp(o - .01, uz, K[:, j]) for j in (0, 1)]); q /= np.linalg.norm(q); nn = np.array([-q[1], q[0]]); der = .030 if e < .064 else .060
        dar = 1 - .16 * (bz * .5 + .5); lx, ly = bx * e / 2 * .975 * dar, by * der / 2 + der / 2 + .010 * (bz * .5 + .5) ** 2; zz = kenar + sg * (bz * .5 + .5) * h - dus(o)
        for s in (1, -1):
            n = sum(len(x) for x in V); W = np.stack([x0 + s * (p[0] + lx * q[0] + ly * nn[0]), on + geri + p[1] + lx * q[1] + ly * nn[1], zz], -1).reshape(-1, 3); V.append(W); F.append(Q + n); t = (bz.ravel() * .5 + .5)[:, None]; C.append(np.array([.84, .77, .65]) * (1 - t * .25) * (1 - .45 * np.abs(bx.ravel())[:, None] ** 5) + np.array([.02, -.03, -.05]) * t)
    # dis eti: yay boyunca boru
    son = 1.42 if ust else float(np.interp(sum(en), uz, th)); s = np.linspace(-son, son, 90); f = np.linspace(0, 2 * np.pi, 16, endpoint=False); G = np.array([[x0 + (.245 - geri * .6 - .022 + .020 * np.cos(u)) * np.sin(t), on + geri + .020 + (.40 - geri) * (1 - np.cos(t)) - .017 * np.cos(u) * np.cos(t), kenar + sg * (.098 + .030 * np.sin(u)) - dus(float(np.interp(abs(t), th, uz)))] for t in s for u in f]); n = sum(len(x) for x in V); I = np.arange(90 * 16).reshape(90, 16)
    V.append(G); F.append(np.stack([I[:-1], np.roll(I, -1, 1)[:-1], np.roll(I, -1, 1)[1:], I[1:]], -1).reshape(-1, 4) + n); C.append(np.tile([.42, .13, .11], (len(G), 1))); return np.vstack(V), np.vstack(F), np.vstack(C)
def dil_agi(on, zo, x0):
    a, b = np.meshgrid(np.linspace(-np.pi / 2, np.pi / 2, 30), np.linspace(-np.pi, np.pi, 40, endpoint=False), indexing='ij'); X, Y, Z = np.cos(a) * np.cos(b), np.cos(a) * np.sin(b), np.sin(a); V = np.stack([x0 + .150 * X, on + .27 + .20 * Y, zo - .068 + .040 * Z - .012 * np.exp(-(X / .18) ** 2) * (Z > 0) * Z], -1).reshape(-1, 3); I = np.arange(1200).reshape(30, 40); return V, np.stack([I[:-1], np.roll(I, -1, 1)[:-1], np.roll(I, -1, 1)[1:], I[1:]], -1).reshape(-1, 4), np.tile([.40, .12, .11], (1200, 1))
def surucu(hedef, yol, govde, degisken, ifade):
    d = hedef.driver_add(yol).driver; d.type = 'SCRIPTED'
    for ad, k in degisken: x = d.variables.new(); x.name = ad; x.type = 'SINGLE_PROP'; g = x.targets[0]; g.id_type = 'KEY'; g.id = govde.data.shape_keys; g.data_path = 'key_blocks["%s"].value' % k
    d.expression = ifade
def calis(a):
    t0 = time.time(); girdi, cikti = a[:2]; ek = dict(x.split('=', 1) for x in a[2:]); de = lambda m: print('%-12s %.0f sn' % (m, time.time() - t0), flush=True); assert os.path.abspath(girdi) != os.path.abspath(cikti), 'girdinin ustune yazilmaz'
    bpy.ops.wm.open_mainfile(filepath=girdi); bpy.context.view_layer.update(); L = [o for o in bpy.data.objects if o.type == 'MESH']; kafa = bpy.data.objects.get(ek.get('kafa', 'kafa')) or max(L, key=lambda o: len(o.data.vertices)); m = kafa.data; assert m.shape_keys is None, 'kafada zaten anahtar var'
    assert np.allclose(np.array(kafa.matrix_world), np.eye(4)), 'once kafanin donusumunu uygula'
    gad = ek['goz'].split(',') if 'goz' in ek else ['goz', 'goz_aki', 'iris', 'kornea']; G = [o for o in L if o.name.split('.')[0] in gad]; assert G, 'goz nesnesi bulunamadi (goz=ad1,ad2)'; goz = [dunya(o) for o in G]
    n = len(m.vertices); v0 = oku3(m.vertices, n); v = v0.astype(float); l = oku3(m.loops, len(m.loops), np.int32, 1, 'vertex_index'); s = oku3(m.polygons, len(m.polygons), np.int32, 1, 'loop_start'); renk = oku3(m.attributes['Renk'].data, n, np.float32, 4, 'color')
    J = ek.get('isaret') or os.path.splitext(cikti)[0] + '_isaret.json'
    if 'isaret' not in ek and os.path.exists(J):
        if os.path.getmtime(J) < os.path.getmtime(girdi): E = os.path.splitext(J)[0] + '_eski.json'; os.replace(J, E); print('ISARET: kafa isaret dosyasindan yeni, yeniden olculecek; eskisi ->', E)
        else: print('ISARET: var olan dosya kullanildi ->', J)
    if not os.path.exists(J): I = isaret.bul(v, renk[:, :3], goz, l); json.dump(I, open(J, 'w', encoding='utf8'), indent=1); print('ISARET: yuzden olculdu ->', J)
    I = json.load(open(J, encoding='utf8')); 
    for k in ek:
        if k.startswith('n_'): I[k[2:]] = [float(q) for q in ek[k].split(',')]                # tek nokta parametreden: n_kas_ic_L=x,y,z
    de('okundu')
    v2, l2, kop, yu, ya, yan = yar(v, l, s, I); B, F4, F3, BB = agiz_ici(v2, yu, ya, I); Y = Yuz(v2, I, goz, yan, v[yu], float(ek.get('cene', 18)), float(ek.get('kapak', .017)), l2, [o.name for o in G]); de('hazir')
    # kese deriden disari cikmasin (cenesi geride yuzlerde alt dudagin altinda gorunuyordu)
    g = Izgara(-.45, .45, -1.0, -.2, .01); on_ = v[:, 1] < -.3; A = g.enb(v[on_, 0], v[on_, 2], -v[on_, 1]); A = np.where(np.isfinite(A), A, g.bulan(A, .02))
    for _ in range(3): A[1:-1, 1:-1] = np.minimum.reduce([A[1 + p:g.nx - 1 + p, 1 + r:g.nz - 1 + r] for p in (-1, 0, 1) for r in (-1, 0, 1)])
    sr = np.r_[np.repeat(np.arange((len(B) - 1) // (len(yu) * 2 - 2)), len(yu) * 2 - 2), 9]; ge = -g.oku(g.bulan(A, .015), B[:, 0], B[:, 2]) + .028; B[:, 1] = np.maximum(B[:, 1], np.where(sr >= 3, ge, -9))
    for o in G:
        for t, h in Y.HK.items():
            if o.name.split('.')[0] == 'goz_aki' and dunya(o)[:, 0].mean() * h.sg > 0: c = oku3(o.data.vertices, len(o.data.vertices)); o.data.vertices.foreach_set('co', (c + h.kanat(dunya(o)) @ np.linalg.inv(np.array(o.matrix_world)[:3, :3]).T).astype(np.float32).ravel()); o.data.update()
    # yeni ag: asil noktalar ayni sirada, ayni degerde
    kul = lambda A: np.vstack([A, A[kop]]) if A.ndim > 1 else np.r_[A, A[kop]]; nt, nb = len(v2), len(B); M = bpy.data.meshes.new(m.name + '_mimik'); lt = np.r_[l2, F4.ravel(), F3.ravel()]; st = np.r_[s, len(l2) + np.arange(len(F4)) * 4, len(l2) + F4.size + np.arange(len(F3)) * 3]
    P0 = np.vstack([kul(v0), B.astype(np.float32)]).astype(np.float32); M.vertices.add(nt + nb); M.vertices.foreach_set('co', P0.ravel()); M.loops.add(len(lt)); M.loops.foreach_set('vertex_index', lt.astype(np.int32)); M.polygons.add(len(st)); M.polygons.foreach_set('loop_start', st.astype(np.int32)); M.update(calc_edges=True); assert not M.validate(), 'ag bozuk'
    M.polygons.foreach_set('use_smooth', np.ones(len(st), bool)); t = np.clip(1 - np.repeat(np.arange((nb - 1) // (len(yu) * 2 - 2)), len(yu) * 2 - 2) / 2.5, 0, 1); ic = np.zeros((nb, 3)); ic[:-1] = np.array([.05, .012, .011]) * (1 - t[:, None]) + np.array([.24, .065, .055]) * t[:, None]
    def nit(ad, tip, alan, A, k): x = M.attributes.new(ad, tip, 'POINT'); x.data.foreach_set(alan, A.astype(np.float32).ravel())
    for x in m.attributes:
        if x.domain == 'POINT' and not x.name.startswith('.') and x.name != 'position' and x.data_type in ('FLOAT', 'FLOAT_COLOR'):
            k, al = (1, 'value') if x.data_type == 'FLOAT' else (4, 'color'); A = oku3(x.data, n, np.float32, k, al); A = kul(A); nit(x.name, x.data_type, al, np.vstack([A, np.c_[ic, np.ones(nb)]]) if k == 4 else np.r_[A, np.full(nb, {'Puruz': .95, 'Parlak': 0.}.get(x.name, np.median(A)))], k)
    # kapali goz rengi: kapak kivriminin koyu boyasi kapaninca iz gibi kaliyordu
    Rk = kul(renk).astype(float); Kp = Rk.copy()
    for t in 'LR':
        if t in Y.HK: i, c = Y.HK[t].renk(Rk); Kp[i] = c; continue
        w = Y.W[t]; g = w['g']; i = w['i']; r2 = np.hypot((g.X - w['xo']) / ((w['xd'] - w['xi']) / 2 + .070), np.where(g.Z > w['zo'], (g.Z - w['zo']) / (w['zu'] - w['zo'] + .066), (w['zo'] - g.Z) / (w['zo'] - w['za'] + .035))) < 1; ii, jj = np.rint((w['x'] - g.x0) / g.e).astype(int), np.rint((w['z'] - g.z0) / g.e).astype(int); say = np.zeros((g.nx, g.nz)); np.add.at(say, (ii, jj), 1); du = w['z'] - np.interp(w['x'], w['xs'], w['U']); f = ss(du, .009, .020) * tepe(np.clip((g.oku(np.hypot((g.X - w['xo']) / ((w['xd'] - w['xi']) / 2 + .070), (g.Z - w['zo']) / (w['zu'] - w['zo'] + .066)), w['x'], w['z']) - .75) / .3, 0, 1) ** 2)
        for c in range(3): A = np.zeros((g.nx, g.nz)); np.add.at(A, (ii, jj), Rk[i, c]); A = np.where(say > 0, A / np.maximum(say, 1), -np.inf); A = np.where(np.isfinite(A), A, g.bulan(A, .006)); Kp[i, c] = Kp[i, c] * (1 - f) + g.oku(g.zar(A, r2, 1500), w['x'], w['z']) * f
    nit('Renk_kapali', 'FLOAT_COLOR', 'color', np.vstack([Kp, np.c_[ic, np.ones(nb)]]), 4); nit('Sol', 'FLOAT', 'value', (P0[:, 0] > 0).astype(np.float32), 1)
    for x in m.materials: M.materials.append(x)
    kafa.data = M; ad0 = m.name; bpy.data.meshes.remove(m); M.name = ad0; de('ag')
    # anahtarlar
    kafa.shape_key_add(name='Basis', from_mix=False); D0 = {}; ek_w = Y.ic_agirlik(BB); kes = np.zeros((nb, 3))
    def tam(K):
        """ten + agiz ici. Kese, yarik kenarindaki noktanin hareketini alir (dudak kalkinca ic yuzu de kalkar), derinde soner"""
        R = Y.poz(K); hal = np.r_[yu, ya[-2:0:-1]]; k = len(hal); j = (nb - 1) // k; C = K.get('cene_ac', 0.); T = R[hal] - (Y.cene_don(v2[hal], C, *Y.yarik(v2[hal, 0], v2[hal, 2], yan[hal]), W=None) if C else 0); so = np.clip(1 - np.arange(j) / 5., 0, 1); b = np.vstack([(so[:, None, None] * T[None]).reshape(-1, 3), np.zeros((1, 3))])
        if C: b += Y.cene_don(B, C, None, None, W=ek_w, kose=True)
        return np.vstack([R, b]).astype(np.float32)
    def ekle(ad, R): kb = kafa.shape_key_add(name=ad, from_mix=False); kb.data.foreach_set('co', (P0 + R).ravel()); kb.slider_min, kb.slider_max = 0, 1; return kb
    for ad in anahtarlar(): D0[ad] = tam({ad: 1.}); ekle(ad, D0[ad]); print('  %-20s oynayan %7d  en cok %.1f mm' % (ad, (np.abs(D0[ad]).max(1) > 1e-6).sum(), np.linalg.norm(D0[ad], axis=1).max() * 115), flush=True)
    de('anahtar')
    for ad, (k, b) in DUZELT.items(): kb = ekle(ad, fark(Y, ad, D0, tam)); kb.slider_min = -1; surucu(kb, 'value', kafa, list(zip('ab', k)), b)
    de('duzeltici')
    # bagli nesneler: dis, dil, varsa kas/sakal/kirpik
    zo, on = I['agiz_orta'][2], I['agiz_orta'][1] + .032; ust = ag('dis_ust', *dis_sirasi(True, on, zo, Y.x0), .18); alt = ag('dis_alt', *dis_sirasi(False, on, zo, Y.x0, .022), .18); dil = ag('dil', *dil_agi(on, zo, Y.x0), .3)
    for o in (alt, dil): V = dunya(o); o.shape_key_add(name='Basis'); kb = o.shape_key_add(name='cene_ac', from_mix=False); kb.data.foreach_set('co', (V + Y.cene_don(V, 1., None, None, W=np.ones(len(V)))).astype(np.float32).ravel()); surucu(kb, 'value', kafa, [('a', 'cene_ac')], 'a')
    ad = ek['bagli'].split(',') if 'bagli' in ek else [o.name for o in bpy.data.objects if any(k in o.name.lower() for k in ('kas', 'kirpik', 'sakal', 'biyik', 'brow', 'lash', 'beard')) and o is not kafa]
    for a_ in ad: bagla(bpy.data.objects[a_], kafa, P0, D0, Y, tam, len(v2))
    # malzeme: kapali goz rengi
    for mt in M.materials:
        N = mt.node_tree; c = next((x for x in N.nodes if x.type == 'VERTEX_COLOR' and x.layer_name == 'Renk'), None)
        if not c: continue
        hd = [k.to_socket for k in c.outputs[0].links]; k2 = N.nodes.new('ShaderNodeVertexColor'); k2.layer_name = 'Renk_kapali'; so = N.nodes.new('ShaderNodeAttribute'); so.attribute_name = 'Sol'; kr = N.nodes.new('ShaderNodeMix'); kr.data_type = 'FLOAT'; mx = N.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; soket = lambda d, ad_, tip: next(q for q in d if q.name == ad_ and q.type == tip)
        for y, tr in (('A', 'R'), ('B', 'L')): vn = N.nodes.new('ShaderNodeValue'); vn.label = 'goz_kirp_' + tr; surucu(vn.outputs[0], 'default_value', kafa, [('a', 'goz_kirp_' + tr)], 'a'); N.links.new(vn.outputs[0], soket(kr.inputs, y, 'VALUE'))
        N.links.new(so.outputs['Fac'], soket(kr.inputs, 'Factor', 'VALUE')); N.links.new(soket(kr.outputs, 'Result', 'VALUE'), soket(mx.inputs, 'Factor', 'VALUE')); N.links.new(c.outputs[0], soket(mx.inputs, 'A', 'RGBA')); N.links.new(k2.outputs[0], soket(mx.inputs, 'B', 'RGBA'))
        for h in hd: N.links.new(soket(mx.outputs, 'Result', 'RGBA'), h)
    # ifadeler zaman cizgisinde: 0 notr, sonra her 20 karede biri
    KB = M.shape_keys.key_blocks; sc = bpy.context.scene; sc.frame_start, sc.frame_end = 0, 20 * len(IFADE)
    for j, (ad, K) in enumerate([('Nötr', {})] + list(IFADE.items())):
        sc.timeline_markers.new(ad, frame=j * 20)
        for k in anahtarlar(): KB[k].value = K.get(k, 0.); KB[k].keyframe_insert('value', frame=j * 20)
    sc.frame_set(0); kafa['mimik_nokta'] = n; kafa['mimik_ten_yuz'] = len(s); kafa['mimik_yarik'] = json.dumps(dict(ust=yu[1:-1].tolist(), alt=ya[1:-1].tolist())); kafa['mimik_girdi'] = os.path.abspath(girdi); kafa['mimik_isaret'] = os.path.abspath(J); kafa['mimik_ifade'] = json.dumps(IFADE, ensure_ascii=False)
    if ek.get('ad') == 'arkit':
        for k in anahtarlar(): KB[k].name = ARKIT[k[:-2] if k[-2:] in ('_L', '_R') else k] + {'_L': 'Left', '_R': 'Right'}.get(k[-2:], '')
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(cikti), compress=True); de('kaydedildi'); print('nokta', n, '->', len(P0), 'anahtar', len(KB) - 1)
def bagla(o, kafa, P0, D0, Y, tam, nten):
    """ayri kas/sakal/kirpik nesnesi: her noktasi en yakin ten noktalarinin hareketini alir"""
    from mathutils.kdtree import KDTree
    if o.type == 'MESH': V = dunya(o)
    elif o.type == 'CURVE': print('BAGLI: %s egri nesnesi, once aga cevir' % o.name); return
    else: print('BAGLI: %s turu (%s) desteklenmiyor, once aga cevir' % (o.name, o.type)); return
    b = np.nonzero((P0[:nten, 1] < V[:, 1].max() + .1) & (P0[:nten] > V.min(0) - .05).all(1) & (P0[:nten] < V.max(0) + .05).all(1))[0]; T = KDTree(len(b))
    for j, i in enumerate(b): T.insert(P0[i], j)
    T.balance(); S = [T.find_n(p, 4) for p in V]; ix = b[np.array([[q[1] for q in r] for r in S])]; w = 1 / (np.array([[q[2] for q in r] for r in S]) + 1e-4); w /= w.sum(1)[:, None]; Mi = np.linalg.inv(np.array(o.matrix_world))[:3, :3]; c0 = oku3(o.data.vertices, len(V)); o.shape_key_add(name='Basis')
    KB = kafa.data.shape_keys.key_blocks
    for kb in KB[1:]:
        q = np.empty(len(P0) * 3, np.float32); kb.data.foreach_get('co', q); d = ((q.reshape(-1, 3) - P0)[ix] * w[..., None]).sum(1)
        if np.abs(d).max() < 1e-6: continue
        y = o.shape_key_add(name=kb.name, from_mix=False); y.data.foreach_set('co', (c0 + d @ Mi.T).astype(np.float32).ravel()); y.slider_min = -1; surucu(y, 'value', kafa, [('a', kb.name)], 'a')
    print('BAGLI:', o.name, len(V), 'nokta,', len(o.data.shape_keys.key_blocks) - 1, 'anahtar')
