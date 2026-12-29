# -*- coding: utf-8 -*-
"""Onizleme: gunes, kubbe, kamera, kare tablosu. EEVEE."""
import bpy, numpy as np, os, math
from mathutils import Vector
import bitki
def kur(w=900, h=900, ornek=32, gok=True, R=400):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_EEVEE'; sc.eevee.taa_render_samples = ornek; sc.render.resolution_x, sc.render.resolution_y = w, h; sc.render.resolution_percentage = 100; sc.view_settings.view_transform = 'Standard'; sc.world = bpy.data.worlds.new('w'); sc.world.use_nodes = True; next(n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND').inputs[1].default_value = 0
    l = bpy.data.lights.new('gunes', 'SUN'); l.energy = math.pi; l.angle = math.radians(1.5); o = bpy.data.objects.new('gunes', l); o.rotation_euler = Vector(bitki.GUNES).to_track_quat('Z', 'Y').to_euler(); sc.collection.objects.link(o)
    c = bpy.data.cameras.new('kam'); k = bpy.data.objects.new('kam', c); sc.collection.objects.link(k); sc.camera = k; c.clip_end = 2000
    if gok:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=24, radius=R); g = bpy.context.object; g.name = 'gok'; g.visible_shadow = False; m = bpy.data.materials.new('gok'); d = bitki.Dg(m); z = d('ShaderNodeSeparateXYZ', d.v('NORMALIZE', d('ShaderNodeTexCoord', cik=3)), cik=2); t = d.S(z, -.02, .55); d.t.links.new(d('ShaderNodeEmission', d.lerp(t, (.78, .88, .92), (.20, .45, .78)), 1.), d.t.nodes.new('ShaderNodeOutputMaterial').inputs[0]); g.data.materials.append(m); g.data.shade_smooth()
    return sc
def bak(yer, hedef, mm=50, orto=None):
    k = bpy.context.scene.camera; k.location = yer; k.rotation_euler = (Vector(hedef) - Vector(yer)).to_track_quat('-Z', 'Y').to_euler(); k.data.lens = mm; k.data.type = 'ORTHO' if orto else 'PERSP'
    if orto: k.data.ortho_scale = orto
def cek(yol=None):
    sc = bpy.context.scene; f = yol or os.path.join(bpy.app.tempdir, 'k.png'); sc.render.filepath = f; bpy.ops.render.render(write_still=True)
    if yol: return
    im = bpy.data.images.load(f); a = np.array(im.pixels[:], np.float32).reshape(im.size[1], im.size[0], 4)[..., :3]; bpy.data.images.remove(im); return a
def tablo(satir, yol):
    T = np.vstack([np.hstack(r) for r in satir[::-1]]); h, w = T.shape[:2]; im = bpy.data.images.new('t', w, h); im.pixels.foreach_set(np.dstack([T, np.ones((h, w), np.float32)]).astype(np.float32).ravel()); im.filepath_raw = yol; im.file_format = 'PNG'; im.save(); print('goruntu', yol)
def tohumlar(M, yol, tur='kahraman', boy=6, liste=(1, 2, 3, 4, 5, 6), **ayar):
    """Ust sira yalniz govde, alt sira tacli hal; sutun = tohum. Agac bir kez kurulur (tohum basina 10-20 sn)."""
    U = [[], []]
    for t in liste:
        A = bitki.agac_kur(tur, boy, t, **ayar)[0]
        for k, a in enumerate((A.yalniz(0), A)): o = a.nesne('t', M); bak((boy * .8, -boy * 2.2, boy * .6), (0, 0, boy * .5), 50); U[k].append(cek()); bpy.data.objects.remove(o)
    tablo(U, yol)
def zemin(boy=60, renk=(.245, .40, .115), bolum=1):
    """bolum: kenar basina bolme; maske yazilacaksa 15-20 cm'de bir nokta olsun."""
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=bolum, y_subdivisions=bolum, size=boy); o = bpy.context.object; kn = len(o.data.loops); o.data.materials.append(bitki.malzeme('zemin', None, renk=lambda d: d('ShaderNodeRGB'))); n = o.data.materials[0].node_tree.nodes; next(x for x in n if x.type == 'RGB').outputs[0].default_value = (*renk, 1)
    c = o.data.color_attributes.new(name='Ruzgar', type='FLOAT_COLOR', domain='CORNER'); c.data.foreach_set('color', [1.] * 4 * kn); u = o.data.uv_layers.new(name='Ton'); u.uv.foreach_set('vector', [.5] * 2 * kn); return o
