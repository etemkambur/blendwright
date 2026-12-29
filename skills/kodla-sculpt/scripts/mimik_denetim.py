# -*- coding: utf-8 -*-
"""mimik_denetim.py -- <mimik.blend> [temel|ifade] [ifadem.json] [girdi.blend]   temel: anahtarlar tek tek; ifade: hazir ifadeler ya da json'dakiler. Sayilar Blender'in kendi hesapladigi (evaluated) agdan okunur"""
import sys, os, json, time; sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); a = sys.argv[sys.argv.index('--') + 1:]
import bpy, numpy as np; from mathutils import Vector; from mathutils.bvhtree import BVHTree; from mimik import *; from mimik_kur import oku3, dunya
t0 = time.time(); bpy.ops.wm.open_mainfile(filepath=a[0]); kafa = next(o for o in bpy.data.objects if 'mimik_ifade' in o); n = int(kafa['mimik_nokta']); I = json.load(open(kafa['mimik_isaret'], encoding='utf8')); IF = json.loads(kafa['mimik_ifade']); KB = kafa.data.shape_keys.key_blocks; kafa.data.shape_keys.animation_data.action = None
girdi = next((x for x in a[1:] if x.endswith('.blend')), kafa['mimik_girdi']); mod = next((x for x in a[1:] if x in ('temel', 'ifade')), 'temel')
for x in a[1:]:
    if x.endswith('.json'): IF = json.loads(open(x, encoding='utf8').read()); mod = 'ifade'
with bpy.data.libraries.load(girdi) as (s, d): d.objects = ['kafa' if 'kafa' in s.objects else max(s.objects)]
G0 = oku3(d.objects[0].data.vertices, n)
adlar = [k.name for k in KB if not k.name.startswith(('Basis', 'ara_', 'duz_'))]
def kur(K, ad=None):
    for k in adlar: KB[k].value = K.get(k, 0.)
    bpy.context.view_layer.update(); e = kafa.evaluated_get(bpy.context.evaluated_depsgraph_get()); return oku3(e.data.vertices, len(e.data.vertices))
v0 = kur({}); print('NOTR  nokta %d  farkli %d  en buyuk fark %g' % (n, (v0[:n] != G0).any(1).sum(), np.abs(v0[:n] - G0).max())); v = v0.astype(float)
m = kafa.data; l = oku3(m.loops, len(m.loops), np.int32, 1, 'vertex_index'); st = oku3(m.polygons, len(m.polygons), np.int32, 1, 'loop_start'); top = np.diff(np.r_[st, len(l)])
goz = [o for o in bpy.data.objects if o.name.split('.')[0] in ('goz_aki', 'kornea')]; GV = [dunya(o) for o in goz]; GA = [o for o in bpy.data.objects if o.name.split('.')[0] in ('goz', 'goz_aki', 'iris', 'kornea')]; Y = Yuz(v[:n], I, GV if 'goz_aki' not in [o.name for o in GA] else [dunya(o) for o in GA], l=l[:st[kafa['mimik_ten_yuz']]], gozad=[o.name for o in GA])
ucgen = lambda o: [tuple(p.vertices) for p in o.data.polygons]
T = BVHTree.FromPolygons([tuple(p) for g in GV for p in g], [tuple(int(x) + k for x in f) for o, k in zip(goz, np.cumsum([0] + [len(g) for g in GV])[:-1]) for f in ucgen(o)])
KAP = {}
for t, sg in (('L', 1), ('R', -1)):
    w = Y.W[t]; U, A = (np.interp(w['x'], w['xs'], w[k]) for k in 'UA'); on = ((w['z'] > U + .001) & (w['z'] < U + .07) | (w['z'] < A - .001) & (w['z'] > A - .05)) & (w['x'] > w['xi']) & (w['x'] < w['xd']); KAP[t] = w['i'][on][::3]
def kure(P, t):
    """onden bakista goz yuzeyinin arkasina dusen kapak noktasi (kapak on yuzu); en az pay (mm)"""
    q = P[KAP[t]]; k, en = 0, 9.
    for p in q:
        h = T.ray_cast(Vector((p[0], -3, p[2])), Vector((0, 1, 0)))[0]
        if h is not None: d = float(h.y - p[1]); en = min(en, d); k += d < 0
    return k, len(q), en * 115
def acikta(P, t):
    """kapali gozde ten disinda gorunen goz noktasi: goz yuzeyinden 5 yone isin"""
    sg = 1 if t == 'L' else -1; w = Y.W[t]; f = np.nonzero(np.minimum.reduceat(((np.abs(P[l, 0] - sg * .29) < .22) & (np.abs(P[l, 2] - .04) < .2) & (P[l, 1] < -.4)), st))[0]; b = BVHTree.FromPolygons([tuple(p) for p in P], [tuple(l[st[i]:st[i] + top[i]]) for i in f]); r = 0; N = 0
    for g in GV:
        q = g[(sg * g[:, 0] > w['xi'] + .01) & (sg * g[:, 0] < w['xd'] - .01) & (np.abs(g[:, 2] - w['zo']) < .045) & (g[:, 1] < -.68)][::7]
        for p in q:
            for y in ((0, -1, 0), (.5, -.87, 0), (-.5, -.87, 0), (0, -.87, .5), (0, -.87, -.5)): N += 1; r += b.ray_cast(Vector(p) + Vector(y) * 1e-4, Vector(y))[0] is None
    return r, N
def tasan(P):
    """kapak acikliginin disinda deriden cikan goz noktasi: goz cevresindeki deride ustu ortulu olmayan ve kapak cizgisinin disinda kalan"""
    from mimik_kapak import NK
    k = []
    for t, h in Y.HK.items():
        f = np.nonzero(np.minimum.reduceat((np.abs(P[l] - h.c * [h.sg, 1, 1]) < h.R * 3).all(1), st))[0]; b = BVHTree.FromPolygons([tuple(p) for p in P], [tuple(l[st[i]:st[i] + top[i]]) for i in f]); c = P[h.bas + np.arange(h.N) * h.nt + NK][:, [0, 2]]
        q = np.vstack([dunya(o) for o in GA if o.name.split('.')[0] in ('goz_aki', 'kornea') and dunya(o)[:, 0].mean() * h.sg > 0]); q = q[(q[:, 1] < h.c[1] + .06)][::5]; a, e = c, np.roll(c, -1, 0); ic = np.zeros(len(q), bool)
        for i in range(h.N):
            m = (a[i, 1] > q[:, 2]) != (e[i, 1] > q[:, 2])
            if m.any(): ic[m] ^= q[m, 0] < (e[i, 0] - a[i, 0]) * (q[m, 2] - a[i, 1]) / (e[i, 1] - a[i, 1]) + a[i, 0]
        k.append(sum(b.ray_cast(Vector(p) + Vector((0, -1e-4, 0)), Vector((0, -1, 0)))[0] is None for p in q[~ic]))
    return k
# yarik ciftleri: ust kenar (eski numara) ile alt kenar (yeni numara) notrde ayni yerde
kes0 = json.loads(kafa['mimik_yarik']); CU, CA = np.array(kes0['ust']), np.array(kes0['alt'])
def dudak(P): d = P[CU, 2] - P[CA, 2]; o = P[CU] - P[CA]; return int((d < -.0005).sum()), float(d.min()) * 115, float(d.max()) * 115
bolge = {'goz': lambda c: (np.abs(np.abs(c[:, 0]) - .29) < .20) & (np.abs(c[:, 2] - .06) < .20) & (c[:, 1] < -.6), 'agiz': lambda c: (np.abs(c[:, 0]) < .34) & (np.abs(c[:, 2] + .56) < .20) & (c[:, 1] < -.6)}
kesmaske = np.arange(len(st)) < kafa['mimik_ten_yuz']; BF = {k: np.nonzero(np.minimum.reduceat(f(v)[l], st) & kesmaske)[0] for k, f in bolge.items()}; BF['yuzun geri kalani'] = np.nonzero(np.minimum.reduceat(((v[:, 1] < -.1) & (v[:, 2] > -1.3))[l], st) & kesmaske & ~np.isin(np.arange(len(st)), np.r_[BF['goz'], BF['agiz']]))[0]
def kendi(P, B):
    """ortak noktasi olmayan, birbirini kesen yuz ciftlerindeki yuz sayisi"""
    u, ix = np.unique(np.concatenate([l[st[B] + k][top[B] > k] for k in range(top[B].max())]), return_inverse=True); ye = np.full(len(P), -1); ye[u] = np.arange(len(u)); F = [tuple(ye[l[st[i]:st[i] + top[i]]].tolist()) for i in B]; b = BVHTree.FromPolygons([tuple(p) for p in P[u]], F, epsilon=0.); o = b.overlap(b); s = set()
    for i, j in o:
        if i < j and not set(F[i]) & set(F[j]): s.add(i); s.add(j)
    return len(s)
if mod == 'temel':
    for t in 'LR':
        for k in (0., .25, .5, .75, 1.): P = kur({'goz_kirp_' + t: k}) if k else v0; print('KAPAK %s %.2f  kurenin arkasinda %d / %d  en az pay %.2f mm' % ((t, k) + kure(P, t)), flush=True)
        for ek in ({}, {'gulumse_' + t: 1.}, {'goz_kis_' + t: 1.}, {'kas_cat_' + t: 1.}): P = kur({'goz_kirp_' + t: 1., **ek}); print('KAPALI %s %s  disaridan gorunen goz %d / %d isin' % ((t, list(ek)) + acikta(P, t)), flush=True)
    for k in adlar:
        P = kur({k: 1.}); d = np.abs(P - v0).max(1); y = dudak(P); kar = ''
        if k[-2:] in ('_L', '_R'): sg = 1 if k.endswith('L') else -1; kars = d * (sg * v[:, 0] < -1e-4); o = d > 1e-5; kar = 'karsi tarafta oynayan %d (en uzak x %.3f, en cok %.2f mm)' % ((kars > 1e-5).sum(), np.abs(v[kars > 1e-5, 0]).max(initial=0), kars.max() * 115)
        print('ANAHTAR %-20s dudak giren %d (en az %.2f, en cok %.1f mm)  kulak/ense oynayan %d  %s' % (k, *y, (d[v[:, 1] > .02] > 1e-6).sum(), kar), flush=True)
else:
    for ad, K in [('Nötr', {})] + list(IF.items()): P = kur(K); y = dudak(P); print('IFADE %-12s dudak giren %d (en az %.2f mm)  kapak arkada L %d R %d  aciklik disinda tasan goz %s  kendini kesen yuz: %s' % (ad, y[0], y[1], kure(P, 'L')[0], kure(P, 'R')[0], tasan(P), {k: kendi(P, B) for k, B in BF.items()}), flush=True)
print('sure %.0f' % (time.time() - t0))
