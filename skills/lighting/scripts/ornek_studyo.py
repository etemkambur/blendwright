# -*- coding: utf-8 -*-
"""Calisan ornek: bir modeli duzenlerde ceker. Dosya verilmezse kendi deneme modelini (govde + metal halka + goz) kurar.
    python blender_sira.py -- --factory-startup --python-exit-code 1 -P ornek_studyo.py -- <klasor> [--blend model.blend --nesne Ad1,Ad2] [--duzen klasik,urun] [--az 25] [--el 5] [--mm 85] [--serit 0] [--boyut 480x600] [--son] [--cycles] [--toon] [--oyun]
--cycles verirsen blender_sira.py'ye --agir de ver. Model dosyasi yalniz okunur, kaydedilmez."""
import sys, os; sys.dont_write_bytecode = True; sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/lighting/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from isikrender import *
arg = sys.argv[sys.argv.index('--') + 1:]; K = os.path.abspath(arg[0]); al = lambda k, v: type(v)(arg[arg.index('--' + k) + 1]) if '--' + k in arg else v; var = lambda k: '--' + k in arg
def deneme():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    N = []
    def kat(o, m): o.data.shade_smooth(); o.data.materials.append(m); N.append(o)
    bpy.ops.mesh.primitive_monkey_add(size=1, location=(0, 0, .78)); o = bpy.context.object; o.modifiers.new('s', 'SUBSURF').render_levels = 2; o.modifiers['s'].levels = 2; kat(o, malzeme('boya', (.45, .10, .05), .42))
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=.46, depth=.16, location=(0, .05, .08)); o = bpy.context.object; b = o.modifiers.new('b', 'BEVEL'); b.width = .02; b.segments = 3; kat(o, malzeme('ahsap', (.10, .055, .03), .6)); o.data.shade_auto_smooth(angle=.6) if hasattr(o.data, 'shade_auto_smooth') else None
    bpy.ops.mesh.primitive_torus_add(major_radius=.40, minor_radius=.035, major_segments=96, minor_segments=24, location=(0, .05, .19)); kat(bpy.context.object, malzeme('metal', (.62, .55, .42), .25, 1.)); return N
if var('blend'):
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(al('blend', '')), load_ui=False); N = [bpy.data.objects[a] for a in al('nesne', '').split(',')]
else: N = deneme()
B = tuple(int(v) for v in al('boyut', '480x600').split('x')); g = dict(az=al('az', 25.), el=al('el', 5.), mm=al('mm', 85.), boyut=B)
for d in al('duzen', ','.join(DUZEN)).split(','):
    studyo(N, d, serit=al('serit', 0.), **g); eevee('son' if var('son') else 'deneme'); cek(os.path.join(K, '%s_eevee.png' % d))
    if var('cycles'): print('AYGIT', cycles('sunum')); cek(os.path.join(K, '%s_cycles.png' % d))
if var('toon'): toon(N, **g); cek(os.path.join(K, 'toon.png'))
if var('oyun'): oyun_isik(N, **g); oyun(); cek(os.path.join(K, 'oyun.png'))      # en son: malzemelerde arka yuzu gizler
