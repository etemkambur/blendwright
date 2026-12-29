# -*- coding: utf-8 -*-
"""Ornek: boyasi soyulan metal kap, gercekci, zincirin tamami. Kapi, varil, alet cantasi, makine govdesi icin bunu kopyala.
    python blender_sira.py --agir --bekle 1500 -- --factory-startup --python-exit-code 1 -P ornek_boyali.py -- <cikti> [doku_px 1024] [render_px 640]"""
import bpy, sys, os; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/materials/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from malzeme import *; from sahne import *; from pisir_malzeme import *; from atlas import fbx; import esya
a = sys.argv[sys.argv.index('--') + 1:]; C = os.path.abspath(a[0]); px = int(a[1]) if len(a) > 1 else 1024; rp = int(a[2]) if len(a) > 2 else 640
[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; S = Sahne(C, rp, 64); b = esya.bidon(); KADRAJ = {'on': {}, 'arka': dict(yon=(-1, 1.5, .5)), 'yakin': dict(hedef=(.1, -.06, .36), en=.2)}
def cek(ek): [(S.bak(b, **k), S.cek('bidon_%s_%s' % (n, ek))) for n, k in KADRAJ.items()]
uv_sert(b, px, az=gizli(b)); uv_denetle(b, px, pay_px(px)); yog = px / doku_boyu(b, 1.)[0]; print('yogunluk %.0f piksel/m' % yog); h = ag_haritasi(b, px, 64); K = dict(boy=max(b.dimensions), yog=yog, harita=h)
SURTEN = [((0, 0, .43), .12), ((.16, -.08, 0), .12), ((-.16, .08, .2), .08), ((.16, -.08, .2), .09), ((-.1, -.08, .33), .07)]                  # tutulan kulp, yere degen kose, carpan yanlar
def boya(): m = hazir('boyali', 'B_boya', renk='#59623E', **K); m.asinma(.55, astar='#7A3E2A', bolge=SURTEN, derin=.0004); m.cizik(.35, '#7C8462', 0., .6, bolge=[((0, -.08, .1), .15)]); m.kir(.45, bolge=[((0, 0, 0), .22)]); m.toz(.6); return m
def kapak(): m = hazir('celik', 'B_kapak', renk='#BDBEC0', **K); m.kir(.45); return m
for s, f in zip(b.material_slots, (boya, kapak)): m = f(); print(m.m.name, denetle(m) or 'tamam'); s.material = m.bitir()
cek('yordamsal'); pisir_hepsi(b, h, C, 'Bidon', px); b.data.materials.clear(); b.data.materials.append(pismis('Bidon', C)); [setattr(f, 'material_index', 0) for f in b.data.polygons]; cek('pismis')
fbx([b], os.path.join(C, 'SM_Bidon.fbx'))
