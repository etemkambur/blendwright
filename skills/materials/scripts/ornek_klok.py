# -*- coding: utf-8 -*-
"""Ornek: sert yuzey, gercekci. Klok 19 -> UV -> ag haritasi -> katmanli malzeme -> 4 doku -> pismis kiyas -> FBX.
    blender -b --factory-startup -P ornek_klok.py -- <klok19.blend> <cikti> [doku_px 1024] [render_px 640]
Once blendwright:hard-surface'deki ornek_klok19.py calistirilip sahne .blend olarak kaydedilir; malzeme adlarinin son parcasi (GunMetal...) burada eslenir."""
import bpy, sys, os; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/materials/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from malzeme import *; from sahne import *; from pisir_malzeme import *; from atlas import fbx
a = sys.argv[sys.argv.index('--') + 1:]; kaynak, C = map(os.path.abspath, a[:2]); px = int(a[2]) if len(a) > 2 else 1024; rp = int(a[3]) if len(a) > 3 else 640
bpy.ops.wm.open_mainfile(filepath=kaynak); o = next(x for x in bpy.data.objects if x.name.endswith('Klok19_LOD0'))
[bpy.data.objects.remove(x) for x in list(bpy.data.objects) if x is not o]; o.modifiers.clear(); o.parent = None; o.name = 'Klok19'
S = Sahne(C, rp, 64); KADRAJ = {'on': dict(yon=(1, -.9, .45)), 'sag': dict(yon=(-1, -.5, .25)), 'yakin': dict(yon=(1, -.9, .45), hedef=(.01, -.1, .06), en=.09)}
def cek(ek): [(S.bak(o, **k), S.cek('klok_%s_%s' % (n, ek))) for n, k in KADRAJ.items()]
cek('once'); uv_sert(o, px, az=gizli(o)); uv_denetle(o, px, pay_px(px)); yog = px / doku_boyu(o, 1.)[0]; print('yogunluk %.0f piksel/m' % yog); h = ag_haritasi(o, px, 64)
K = dict(boy=.185, yog=yog, harita=h); agiz = [((0, -.147, .066), .05), ((0, .02, .075), .035)]; el = [((0, 0, 0), .05), ((0, -.05, .02), .04)]      # kilif namlu ucunu, el gezin yanini ve kabzayi surter
def polimer(): m = hazir('polimer', 'K_polimer', **K); m.asinma(.22, '#4A4A4C', 0., .42, bolge=el); m.cizik(.25, '#4C4D50', 0.); m.kir(.32, '#2A241E'); m.toz(.18); return m
def surgu(): m = hazir('koyu_celik', 'K_surgu', **K); m.asinma(.40, bolge=agiz); m.cizik(.35, '#A9AAAD', 1., .35); m.kir(.30, '#241F1A'); return m
def celik(): m = hazir('celik', 'K_celik', renk='#BDBEC0', **K); m.kir(.35, '#241F1A'); return m
F = {'GunPolymer': polimer, 'GunMetal': surgu, 'GunSteel': celik, 'SteelDark': lambda: hazir('koyu_celik', 'K_namlu', renk='#77787B', ruf=.3, **K), 'Black': lambda: hazir('polimer', 'K_siyah', renk='#222224', ruf=.7, **K),
     'White': lambda: hazir('boyali', 'K_beyaz', renk='#E2E0D6', **K), 'Brass': lambda: hazir('pirinc', 'K_pirinc', **K), 'Copper': lambda: hazir('bakir', 'K_bakir', **K)}
for s in o.material_slots: m = F[s.material.name.split('_')[-1]](); print(s.material.name, '->', m.m.name, denetle(m) or 'tamam'); s.material = m.bitir()
cek('yordamsal'); pisir_hepsi(o, h, C, 'Klok19', px); o.data.materials.clear(); o.data.materials.append(pismis('Klok19', C)); [setattr(f, 'material_index', 0) for f in o.data.polygons]; cek('pismis')
fbx([o], os.path.join(C, 'SM_Klok19.fbx'))
