# -*- coding: utf-8 -*-
"""Ornek: organik, stilize cilt. UV'li govde -> ag haritasi -> boyanmis cilt -> Base + Maske.
    blender -b --factory-startup -P ornek_cilt.py -- <govde.blend> <nesne> <cikti> [doku_px 1024] [render_px 640]"""
import bpy, sys, os; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/materials/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from malzeme import *; from sahne import *; from pisir_malzeme import *
a = sys.argv[sys.argv.index('--') + 1:]; a[0] = os.path.abspath(a[0]); C = os.path.abspath(a[2]); px = int(a[3]) if len(a) > 3 else 1024; rp = int(a[4]) if len(a) > 4 else 640
[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
with bpy.data.libraries.load(a[0]) as (x, y): AD = list(x.objects); y.objects = [n for n in AD if n == a[1]]
if not y.objects: sys.exit('nesne yok / object not found: %s. Dosyadakiler / in the file: %s' % (a[1], ', '.join(AD)))
g = y.objects[0]; bpy.context.scene.collection.objects.link(g); g.parent = None; g.modifiers.clear(); S = Sahne(C, rp, 64, gorunum='Standard')
E = [(p, r) for x, y_, z, r in ((.10, -.06, .46, .10), (.13, -.02, .04, .14), (.40, .05, 1.17, .08), (.60, -.09, .88, .15), (.27, .0, 1.38, .13)) for p in ((x, y_, z), (-x, y_, z))]      # diz, ayak, dirsek, el, omuz
h = ag_haritasi(g, px, 128); print('yogunluk %.0f' % (px / doku_boyu(g, 1.)[0]))
m = stilize('cilt', 'S_cilt', boy=1.6, yog=px / doku_boyu(g, 1.)[0], harita=h, ruf=.62, z=(0, 1.6), firca=.55, kenar=.55, oyuk=1., ust=.6, gecis=.45, allik=('#E0705E', .6, E)); g.data.materials.clear(); g.data.materials.append(m.bitir())
K = {'on': dict(yon=(.35, -1.6, .25)), 'arka': dict(yon=(-.5, 1.6, .3)), 'el': dict(yon=(.8, -1.2, .4), hedef=(.58, -.08, .92), en=.5)}
[(S.bak(g, **k), S.cek('cilt_%s_yordamsal' % n)) for n, k in K.items()]; pisir_hepsi(g, h, C, 'Govde', px, normal=False); g.data.materials.clear(); g.data.materials.append(pismis('Govde', C)); [(S.bak(g, **k), S.cek('cilt_%s_pismis' % n)) for n, k in K.items()]
