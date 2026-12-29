# -*- coding: utf-8 -*-
"""Salkim sogut, altinda cimen ve cicek: doku -> agac -> kontrol gorseli -> ruzgar olcumu -> sacma + CSV -> gorsel -> FBX + geri okuma.
Weeping willow with grass and flowers under it: textures, tree, check sheet, wind measurement, scatter + CSV, renders, FBX + read-back.
    python blender_sira.py --sure 500 --bekle 1500 -- --factory-startup --python-exit-code 1 -P ornek_sogut.py -- <cikti / output folder>
CSV 'tur' (type) = FBX file name: Cimen_A, Cimen_B, Papatya, Sari."""
import sys, os, math; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/plants/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from sahne import *; from bitki import *; import dagit, doku, sarkan
from collections import Counter
K = os.path.abspath(sys.argv[-1]); D = os.path.join(K, 'doku'); Y = sarkan.atlas(D, renk=dict(cimen=((74, 112, 46), (158, 186, 76)))); doku.kabuk(D, 'mese')
kur(900, 900, 24); sc = bpy.context.scene; L = sarkan.salkim_kur(7, 3); M = malzemeler(D, 'mese'); R = (.150, .285, .052); zemin(120, R).location.z = -.004

# 1) kontrol / check: top row LOD0 from three sides, bottom row LOD0 / 1 / 2 from the same camera
r = [[], []]
for satir, i, a in ((0, 0, 0), (0, 0, 120), (0, 0, 240), (1, 0, 0), (1, 1, 0), (1, 2, 0)):
    o = L[i].nesne('g', M); g = sarkan.golge_kopya(o, Y); w = math.radians(a); bak((math.sin(w) * 19, -math.cos(w) * 19, 5), (0, 0, 3.5), 55); r[satir].append(cek()); bpy.data.objects.remove(g); bpy.data.objects.remove(o)
tablo(r, os.path.join(K, 'kontrol.png'))

# 2) ruzgar / wind (the Blender copy of the shader formula), four moments
V, C = np.vstack(L[0].V), np.vstack(L[0].C); ko = np.r_[0, np.cumsum([len(v) for v in L[0].V])]
kose = np.concatenate([np.array(f) for f in L[0].F]); Cn = np.zeros((len(V), 4)); Cn[kose] = C
Q = [ruzgar(V, Cn, t, genlik=.35) for t in (0, 1.1, 2.3, 3.7)]; kay = np.max([np.linalg.norm(q - V, axis=1) for q in Q], axis=0)
E = np.array([(f[i], f[i - 1]) for f in L[0].F for i in range(len(f))]); u = np.linalg.norm(V[E[:, 0]] - V[E[:, 1]], axis=1); buyuk = u > .02
uza = max((np.abs(np.linalg.norm(q[E[:, 0]] - q[E[:, 1]], axis=1) - u)[buyuk] / u[buyuk]).max() for q in Q)
print('RUZGAR dip kaymasi (z<0.3) %.4f m, en cok %.2f m, kenar uzamasi en cok %.1f%%' % (kay[V[:, 2] < .3].max() if (V[:, 2] < .3).any() else 0, kay.max(), 100 * uza))

# 3) FBX (before scattering: fbx() refuses names that already exist in the scene)
BK = {'Cimen_A': cimen(.30, tohum=1), 'Cimen_B': cimen(.36, tohum=2), 'Papatya': cicek('papatya', .46, 5, 1), 'Sari': cicek('sari', .40, 5, 2)}
sorun = []
for ad, lod in [('Sogut', L)] + list(BK.items()):
    O, y = fbx(os.path.join(K, 'fbx'), ad, lod, M); sorun += fbx_denetle(O, y); [bpy.data.objects.remove(o) for o in O]
print('TOPLAM', 'SORUN YOK' if not sorun else sorun)

# 4) sahne / scene: willow, clumped flowers, grass
for i, a in enumerate(L):
    o = a.nesne('Sogut_LOD%d' % i, M)
    if i: o.hide_set(True); o.hide_render = True
    else: sarkan.golge_kopya(o, Y)
z = zemin(16, R, bolum=96); z.name = 'cim_alani'
def leke(tohum, n, ic=.35, dis=1.0):
    P = np.random.default_rng(tohum).uniform(-5.5, 5.5, (n, 2)); return lambda x, y: max(float(S(math.hypot(x - q[0], y - q[1]), dis, ic)) for q in P)
kenar = lambda x, y: float(S(math.hypot(x, y) + .6 * math.sin(x * 2.1 + y * 1.3), 7.0, 5.2)); cic = leke(4, 16)
dagit.maske_yaz(z, lambda x, y, h, e: kenar(x, y) * float(S(math.hypot(x, y), .45, 1.1)), 'm_cim')
dagit.maske_yaz(z, lambda x, y, h, e: cic(x, y) * kenar(x, y) * (math.hypot(x, y) > 1.0), 'm_cicek')
kol = lambda ad, adlar: dagit.koleksiyon(ad, {n: BK[n][0] for n in adlar}, M, ince=True)          # dict: CSV type names = these keys
s = [dagit.sac(z, kol('Cim', ('Cimen_A', 'Cimen_B')), 'sac_cim', .27, 'm_cim', tohum=1),
     dagit.sac(z, kol('Cicek', ('Papatya', 'Sari')), 'sac_cicek', .36, 'm_cicek', tohum=2)]
P = dagit.noktalari_yaz(s, os.path.join(K, 'noktalar.csv')); print('SAHNE', dict(Counter(q[0] for q in P)))
sc.render.resolution_x, sc.render.resolution_y = 1600, 1100; sc.eevee.taa_render_samples = 40
bak((3.6, -7.0, 1.3), (0, 0, 1.7), 30); cek(os.path.join(K, 'sahne_yakin.png'))
bak((7.0, -16.5, 3.6), (0, 0, 3.2), 45); cek(os.path.join(K, 'sahne.png'))
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(K, 'sogut.blend'))
print('BITTI')
