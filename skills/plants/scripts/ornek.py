# -*- coding: utf-8 -*-
"""Bastan sona calisan ornek: doku -> agac, cam, cali, cimen, cicek -> gorsel -> FBX + geri okuma. Kopyala, turleri degistir.
    python blender_sira.py --sure 240 -- --factory-startup --python-exit-code 1 -P ornek.py -- <cikti klasoru>"""
import sys, os, math; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/plants/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from sahne import *; from bitki import *
K = os.path.abspath(sys.argv[-1]); D = os.path.join(K, 'doku'); doku.atlas(D); [doku.kabuk(D, t) for t in ('mese', 'cam')]; kur(560, 560, 16); zemin(60, (.150, .285, .052)); M, MC = malzemeler(D, 'mese'), malzemeler(D, 'cam')
# ad: (gorsel boyu, tek katli mi, malzeme, [LOD0, LOD1, LOD2])
B = {'Mese': (6.2, False, M, agac_kur('kahraman', boy=6, tohum=5)), 'Cam': (8, False, MC, cam_kur(8, 1)), 'Cali': (1., False, M, cali(.8, 5, 3, meyve=18)), 'Cimen': (.45, True, M, cimen(tohum=1)), 'Papatya': (.5, True, M, cicek('papatya', .45, 5, 1))}
R, S_ = [], []
for ad, (h, ince, m, L) in B.items():
    r = []
    for i, a in ((0, 20), (0, 140), (0, 260), (1, 20), (2, 20)): o = L[i].nesne('g', m, ince=ince); w = math.radians(a); bak((math.sin(w) * h * 2.4, -math.cos(w) * h * 2.4, h * .7), (0, 0, h * .5), 50); r.append(cek()); [bpy.data.objects.remove(x) for x in list(o.children) + [o]]
    R.append(r)                                                    # sutunlar: LOD0 uc yon | LOD1 | LOD2
tablo(R, os.path.join(K, 'kontrol.png'))
for ad, (h, ince, m, L) in B.items(): O, y = fbx(os.path.join(K, 'fbx'), ad, L, m); S_ += fbx_denetle(O, y); [bpy.data.objects.remove(o) for o in O]
print('TOPLAM', 'SORUN YOK' if not S_ else S_)
