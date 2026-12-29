# Ziplayan top: ayni pozlar, uc ayri egri. Zamanlama A1 videosundaki olcu: 24 karelik dongu, temas 11-13, tepe 1 ve 25.
# blender ... -P top.py -- <cikti.png>      Gercek F-curve tutamaclariyla; karakterdeki LIN/SERT ayni kurallarin tablo halidir.
import bpy, sys, os, math, numpy as np; sys.dont_write_bytecode = True; sys.path[:0] = [(__import__('os').environ.get('BLENDWRIGHT_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/rig/scripts', os.path.dirname(os.path.abspath(__file__))]
from anim import *; from mathutils import Matrix
def tutamac(fc, kare, sol=None, sag=None):
    """Bir anahtarin tutamaci. sol='VECTOR': yavaslamadan carpar; sag='VECTOR': yumusamadan firlar. AUTO_CLAMPED: yumusak, asmaz."""
    for k in fc.keyframe_points:
        if abs(k.co.x - kare) < .01:
            if sol: k.handle_left_type = 'FREE'; k.handle_left_type = sol
            if sag: k.handle_right_type = 'FREE'; k.handle_right_type = sag
    fc.update()
def tur(fc, t, h='AUTO_CLAMPED'):
    for k in fc.keyframe_points: k.interpolation = t; k.handle_left_type = k.handle_right_type = h
    fc.update()
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = .15; H = 1.4; S = []
for i, ad in enumerate(('dogrusal', 'hep_yumusak', 'dogru')):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=24, ring_count=14); o = bpy.context.object; o.name = ad; [setattr(p, 'use_smooth', True) for p in o.data.polygons]; o['renk'] = [(.6, .6, .6, 1), (.9, .42, .12, 1), (.25, .8, .35, 1)][i]
    for k, z in {1: H, 11: r, 13: r, 25: H}.items(): o.location = (0, 0, z); o.keyframe_insert('location', index=2, frame=k)
    ez = {1: 1, 9: 1, 10.5: 1.12, 11: 1, 12: .72, 13: 1, 14: 1.12, 17: 1, 25: 1}
    cb = anim_utils.action_get_channelbag_for_slot(o.animation_data.action, o.animation_data.action_slot); z = cb.fcurves.find('location', index=2); tur(z, 'LINEAR' if i == 0 else 'BEZIER')
    if i == 2:
        tutamac(z, 11, sol='VECTOR'); tutamac(z, 13, sag='VECTOR')                                 # yere yavaslamadan girer, yumusamadan cikar; tepede asili kalir
        for k, e in ez.items(): o.scale = (e ** -.5, e ** -.5, e); o.keyframe_insert('scale', frame=k)          # hacim korunur
    z2 = np.array([z.evaluate(k) for k in range(1, 26)]); v = np.diff(z2); S.append((ad, v)); print('%-12s kare basina yol (cm), 7-11: %s | son kare/en hizli %.2f' % (ad, np.round(-100 * v[6:10], 1), -v[9] / -v.min()))
m = sc.world = bpy.data.worlds.new('w'); T = []
# strobe: her karenin kopyasi yan yana
K = []
for i, ad in enumerate(('dogrusal', 'hep_yumusak', 'dogru')):
    o = bpy.data.objects[ad]
    for k in range(1, 26):
        sc.frame_set(k); c = bpy.data.objects.new('c', o.data.copy()); c.matrix_world = Matrix.Translation((0, 1.6 * 0, 0)) @ o.matrix_world; c.location.x = (k - 13) * .16 + (i - 1) * 4.4
        if ad == 'dogru' and 11 <= k <= 13: c.location.z = r * c.scale.z
        a = c.data.color_attributes.new('yan', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', list(o['renk']) * len(c.data.vertices)); sc.collection.objects.link(c)
    o.hide_render = True
sahne((1500, 260)); sc.render.use_stamp = False; bpy.data.objects['Zemin'].scale = (4, 1, 1); bak((0, -1, .02), (0, 0, .72), 13.2, 12); sc.render.filepath = os.path.abspath(sys.argv[sys.argv.index('--') + 1]); bpy.ops.render.render(write_still=True)
