# -*- coding: utf-8 -*-
"""Ornek: elle boyanmis gorunum + atlas. Sandik, cekic, bidon tek malzemede (Normal yok: isik zaten boyali).
    blender -b --factory-startup -P ornek_stilize.py -- <cikti> [atlas_px 1024] [render_px 640]"""
import bpy, sys, os; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/materials/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from malzeme import *; from sahne import *; from pisir_malzeme import *; from atlas import *; import esya
a = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a[0]); px = int(a[1]) if len(a) > 1 else 1024; rp = int(a[2]) if len(a) > 2 else 640
[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; S = Sahne(C, rp, 64, gorunum='Standard'); O = [esya.sandik(), esya.cekic(), esya.bidon()]; YON = {'sandik': (1, -1.5, .7), 'cekic': (1, -.8, .5), 'bidon': (1, -1.5, .6)}
for o in O: uv_sert(o, px, az=gizli(o))                                              # sandigin ici, tahtanin arkasi yer kaplamasin
Y = atlas_uv(O, px, agirlik={'cekic': 1.6})                                            # kucuk ve elde tutulan: daha cok piksel
def kur(o, h):
    K = dict(boy=max(o.dimensions), yog=Y[o.name], harita=h); z = {'sandik': (0, .45), 'cekic': (-.05, .36), 'bidon': (0, .43)}[o.name]; T = lambda r, ek='', **e: stilize(r, 'S_%s_%s%s' % (o.name, r if isinstance(r, str) else 'ozel', ek), z=z, **{**K, **e}).bitir()
    if o.name == 'sandik': M = [T('tahta', damar=0, tahta=.11, gecis=.8, kenar=.8), T('demir', ruf=.5, kenar=.95, firca=.9, ust=.8, gecis=.8), T('pirinc', ruf=.45, kenar=.8), T([('#0E0B12')] * 3 + ['#2A2430'], 'd', kenar=0.), T('tahta', '_y', damar=1, tahta=.11, gecis=.8, kenar=.8)]
    elif o.name == 'cekic': M = [T('demir', ruf=.5, kenar=.95, firca=.9, ust=.8), T('tahta', damar=2, gecis=.3), T('deri', gecis=.8, firca=1.)]
    else: M = [T(('#4A1C22', '#A8402E', '#D0693E', '#F2B07A'), 'kirmizi', ruf=.6, gecis=.9, kenar=.7), T('demir', ruf=.5)]
    for s, m in zip(o.material_slots, M): s.material = m
def kur_ve_bak(o, h): kur(o, h); S.bak(o, YON[o.name]); S.cek(o.name + '_yordamsal')
atlas_pisir(O, kur_ve_bak, C, 'Esya', px, normal=False); m = pismis('Esya', C)
for o in O: o.data.materials.clear(); o.data.materials.append(m); [setattr(f, 'material_index', 0) for f in o.data.polygons]; S.bak(o, YON[o.name]); S.cek(o.name + '_pismis')
fbx(O, os.path.join(C, 'SM_Esya.fbx'))
