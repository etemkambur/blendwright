# -*- coding: utf-8 -*-
"""Dikisli agi UV'ye ac, ada boylarini esitle, paketle, denetle.

    ac(lod0); uv_denetle(lod0, resim='uv.png'); uv_tasi(lod0, lod1); uv_denetle(lod1)

EN: unwrap a seamed mesh, equalise island scale, pack, check.
    ac(o, yontem='MINIMUM_STRETCH', cozunurluk=2048, pay=8, tur=60)    unwrap + pack (pay = padding in pixels)
    uv_tasi(lod0, lod1)                                                copy lod0's corner UVs to the unsubdivided lod1
    uv_denetle(o, cozunurluk=2048, pay=8, resim=None)                  print stats, return problems; resim = stretch map png
"""
import bpy, bmesh, numpy as np, math
def adalar(bm, uv):
    """UV'de bitisik yuz kumeleri."""
    kalan = set(bm.faces); A = []
    while kalan:
        f = kalan.pop(); a = [f]; s = [f]
        while s:
            g = s.pop()
            for l in g.loops:
                for m in l.edge.link_loops:
                    if m.face in kalan:
                        p, q = l[uv].uv, l.link_loop_next[uv].uv; r, t = m[uv].uv, m.link_loop_next[uv].uv
                        if (p - t).length < 1e-6 and (q - r).length < 1e-6 or (p - r).length < 1e-6 and (q - t).length < 1e-6: kalan.discard(m.face); s.append(m.face); a.append(m.face)
        A.append(a)
    return A
def ac(o, yontem='MINIMUM_STRETCH', cozunurluk=2048, pay=8, tur=60):
    """pay: ada cevresinde bos birakilan piksel; iki ada arasi en az 2 x pay olur. Bake payi (margin) bundan buyuk olmasin."""
    vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; o.select_set(True); vl.objects.active = o; me = o.data
    if not me.uv_layers: me.uv_layers.new(name='UVMap')
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.unwrap(method='ANGLE_BASED', margin=.001)
    if yontem == 'MINIMUM_STRETCH': bpy.ops.uv.unwrap(method='MINIMUM_STRETCH', iterations=tur, margin=.001)
    bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale()
    bpy.ops.uv.pack_islands(rotate=True, margin_method='FRACTION', margin=pay / cozunurluk, shape_method='CONCAVE')
    bpy.ops.object.mode_set(mode='OBJECT')
def uv_tasi(lod0, lod1):
    """LOD1, LOD0'in bir kez bolunmemis hali: ayni nokta numarasi. Kose UV'lerini LOD0'dan alir, iki surum tek dokuyu kullanir."""
    a, b = lod0.data, lod1.data; n = len(b.vertices); kn = {}; kom = {}
    for e in a.edges:
        i, j = sorted(e.vertices)
        if i < n <= j: kom.setdefault(j, []).append(i)
    for j, k in kom.items():
        if len(k) == 2: kn[frozenset(k)] = j
    U = a.uv_layers.active.data; Y = {}
    for p in a.polygons:
        v = list(p.vertices); i = next(k for k in v if k < n); Y[i, frozenset(k for k in v if k in kom and i in kom[k])] = U[p.loop_indices[v.index(i)]].uv.copy()
    if not b.uv_layers: b.uv_layers.new(name='UVMap')
    W = b.uv_layers.active.data; eks = 0
    for p in b.polygons:
        v = list(p.vertices)
        for q, i in enumerate(v):
            u = Y.get((i, frozenset((kn[frozenset((i, v[q - 1]))], kn[frozenset((i, v[(q + 1) % len(v)]))]))))
            if u is None: eks += 1
            else: W[p.loop_indices[q]].uv = u
    print('UV tasindi, eksik kose', eks); assert not eks
def uv_denetle(o, cozunurluk=2048, pay=8, resim=None):
    """Gerilme, ters/ust uste ada, doluluk, piksel yogunlugu. Ust uste binmeyi piksel boyayarak bulur.
    resim: UV haritasi png; mavi = az piksel dusen yer, kirmizi = cok, gri = esit."""
    bm = bmesh.new(); bm.from_mesh(o.data); uv = bm.loops.layers.uv.active; bmesh.ops.triangulate(bm, faces=bm.faces); A = adalar(bm, uv); R = 1024; B = np.full((R, R), -1, int); ust = 0; a3 = []; a2 = []; ter = 0; ac_ = []; TB = np.full((R, R), -1, int)
    for k, a in enumerate(A):
        for f in a:
            p = [l.vert.co for l in f.loops]; q = np.array([l[uv].uv[:] for l in f.loops]); s = float((q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[1][1] - q[0][1]) * (q[2][0] - q[0][0])) / 2
            a3.append(f.calc_area()); a2.append(abs(s)); ter += s < 0
            for i in range(3):
                u, v = p[(i + 1) % 3] - p[i], p[(i + 2) % 3] - p[i]; U, Vv = q[(i + 1) % 3] - q[i], q[(i + 2) % 3] - q[i]
                if min(u.length, v.length) > 1e-9 and min(np.linalg.norm(U), np.linalg.norm(Vv)) > 1e-12: ac_.append(abs(u.angle(v) - math.acos(np.clip(U @ Vv / np.linalg.norm(U) / np.linalg.norm(Vv), -1, 1))))
            lo = np.floor(q.min(0) * R).astype(int).clip(0, R - 1); hi = np.ceil(q.max(0) * R).astype(int).clip(1, R); X, Y = np.meshgrid((np.arange(lo[0], hi[0]) + .5) / R, (np.arange(lo[1], hi[1]) + .5) / R)
            if X.size and abs(s) > 1e-12:
                w0 = ((q[1][0] - X) * (q[2][1] - Y) - (q[1][1] - Y) * (q[2][0] - X)) / (2 * s); w1 = ((q[2][0] - X) * (q[0][1] - Y) - (q[2][1] - Y) * (q[0][0] - X)) / (2 * s); ic = (w0 > 1e-6) & (w1 > 1e-6) & (1 - w0 - w1 > 1e-6)
                P = B[lo[1]:hi[1], lo[0]:hi[0]]; ust += int(((P >= 0) & ic).sum()); P[ic] = k; TB[lo[1]:hi[1], lo[0]:hi[0]][ic] = len(a3) - 1
    a3 = np.array(a3); a2 = np.array(a2); dl = a3 > 1e-14; g = np.ones(len(a3)); g[dl] = np.sqrt(a2[dl] / a3[dl]); g[dl] /= np.average(g[dl], weights=a3[dl]);   # sifir alanli ucgen orani nan yapiyordu
    ac_ = np.degrees(ac_); yog = math.sqrt(a2.sum() / a3.sum()) * cozunurluk
    dolu = (B >= 0).mean(); en = 1e9                      # en yakin iki ada arasi (1024 izgarada, kaba)
    for d in range(1, 9):
        s = False
        for ax in (0, 1):
            x, y = (B[d:], B[:-d]) if ax == 0 else (B[:, d:], B[:, :-d]); s |= bool(((x >= 0) & (y >= 0) & (x != y)).any())
        if s: en = (d - 1) * cozunurluk / R; break
    if resim:
        t = np.clip((np.append(g, 1)[TB] - 1) * 2, -1, 1); c = np.stack([.47 + .43 * t.clip(0), .5 - .28 * abs(t), .5 + .43 * (-t).clip(0), np.ones_like(t)], 2); c[TB < 0] = (.1, .11, .13, 1)
        im = bpy.data.images.new('uv_resim', R, R); im.pixels.foreach_set(c.astype(np.float32).ravel()); im.filepath_raw = resim; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)
    S = []
    if ust: S.append('%d piksel ust uste' % ust)
    if 0 < ter < len(a2): S.append('%d ucgen UV\'de ters' % ter)
    if en < pay * .5: S.append('adalar cok yakin: ~%d piksel' % en)
    if np.percentile(g[dl], 98) / np.percentile(g[dl], 2) > 2: S.append('olcek farki buyuk: %.2f' % (np.percentile(g[dl], 98) / np.percentile(g[dl], 2)))
    print('UV %s: %d ada, doluluk %%%.0f, yogunluk %.0f piksel/m, aci sapmasi ort %.1f / %%95 %.1f derece, boy orani %%2-%%98 %.2f-%.2f, ada arasi %s px' % (o.name, len(A), 100 * dolu, yog, ac_.mean(), np.percentile(ac_, 95), np.percentile(g[dl], 2), np.percentile(g[dl], 98), '>=16' if en > 1e8 else '~%d' % en)); print('   %d sifir alanli ucgen (boy oranina katilmadi)' % (~dl).sum()) if (~dl).any() else None; print('   ' + ('UV SORUN YOK' if not S else 'UV SORUN: ' + ' | '.join(S))); bm.free(); return S
