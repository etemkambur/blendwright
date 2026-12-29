# -*- coding: utf-8 -*-
"""Hizli gorsel: s = Sahne(640,480); s.cek('x.png', nesneler, yon=(1,-1.4,.8)); EEVEE, isik kamerayla doner. mat(...) sade malzeme, mat_col(...) kose rengiyle karisan malzeme."""
import bpy, math, os
from mathutils import Vector, Matrix
def _agac(m):
    if not m.node_tree: m.use_nodes = True
    t = m.node_tree; return t, next(x for x in t.nodes if x.type == 'BSDF_PRINCIPLED')
def mat(ad, renk, puruz=.7, metal=0., isik=0.):
    m = bpy.data.materials.new(ad); t, b = _agac(m); m.diffuse_color = (*renk, 1); b.inputs['Base Color'].default_value = (*renk, 1); b.inputs['Roughness'].default_value = puruz; b.inputs['Metallic'].default_value = metal
    if isik: b.inputs['Emission Color'].default_value = (*renk, 1); b.inputs['Emission Strength'].default_value = isik
    return m
def mat_col(ad, taban, R=None, G=None, B=None, puruz=.75, oz='Col', isik=(0, 0, 0)):
    """Col kanallari taban rengini sirayla R, G, B renklerine karistirir (Unity'de Shader Graph Vertex Color + Lerp ayni is)."""
    m = bpy.data.materials.new(ad); t, b = _agac(m); N, L = t.nodes, t.links.new; at = N.new('ShaderNodeAttribute'); at.attribute_name = oz; se = N.new('ShaderNodeSeparateColor'); L(at.outputs['Color'], se.inputs[0]); once = None; m.diffuse_color = (*taban, 1); b.inputs['Roughness'].default_value = puruz
    for i, c in enumerate((R, G, B)):
        if c is None: continue
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; q = [k for k in x.inputs if k.enabled]; L(se.outputs[i], q[0]); q[1].default_value = (*taban, 1); q[2].default_value = (*c, 1)
        if once: L(once, q[1])
        once = next(k for k in x.outputs if k.enabled)
        if isik[i]: e = N.new('ShaderNodeMath'); e.operation = 'MULTIPLY'; L(se.outputs[i], e.inputs[0]); e.inputs[1].default_value = isik[i]; L(e.outputs[0], b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value = (*c, 1)
    L(once, b.inputs['Base Color']); return m
def mat_izgara(ad, r1=(.75, .75, .72), r2=(.25, .3, .38), uv='UVMap', kare=4):
    """UV denetimi: damali doku. Kareler esit ve dik gorunmeli; bir karo = 1/kare UV."""
    m = bpy.data.materials.new(ad); t, b = _agac(m); N, L = t.nodes, t.links.new; u = N.new('ShaderNodeUVMap'); u.uv_map = uv; c = N.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value = kare; c.inputs[1].default_value = (*r1, 1); c.inputs[2].default_value = (*r2, 1); L(u.outputs[0], c.inputs[0])
    g = N.new('ShaderNodeSeparateXYZ'); L(u.outputs[0], g.inputs[0]); L(c.outputs[0], b.inputs['Base Color']); m.diffuse_color = (*r1, 1); return m
class Sahne:
    def __init__(s, en=640, boy=480, gok=(.42, .5, .6), motor='BLENDER_EEVEE', saydam=False, guc=4.2):
        s.sc = sc = bpy.context.scene; sc.render.engine = motor; sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = en, boy, 100; sc.render.film_transparent = saydam; sc.view_settings.view_transform = 'Standard' if saydam else 'AgX'; sc.view_settings.look = 'None' if saydam else 'AgX - Medium High Contrast'
        if motor == 'BLENDER_EEVEE': sc.eevee.taa_render_samples = 16
        [bpy.data.objects.remove(o) for o in list(sc.objects) if o.get('cek')]                    # ikinci Sahne isigi iki katina cikarmasin
        w = bpy.data.worlds.new('W'); sc.world = w
        if not w.node_tree: w.use_nodes = True
        b = next(x for x in w.node_tree.nodes if x.type == 'BACKGROUND'); b.inputs[0].default_value = (*gok, 1); b.inputs[1].default_value = .45
        s.kam = bpy.data.objects.new('Kam', bpy.data.cameras.new('Kam')); s.kam['cek'] = 1; sc.collection.objects.link(s.kam); sc.camera = s.kam; s.kam.data.lens = 50; s.kam.data.clip_end = 2000; s.isik = []
        for g, e in (((50, 0, 48), guc), ((62, 0, -75), guc * .12)):
            l = bpy.data.lights.new('G', 'SUN'); l.energy = e; l.angle = .05; o = bpy.data.objects.new('G', l); o['cek'] = 1; sc.collection.objects.link(o); s.isik.append((o, Matrix.Rotation(math.radians(g[2]), 3, 'Z') @ Matrix.Rotation(math.radians(g[0]), 3, 'X')))
    def kutu(s, O):
        dg = bpy.context.evaluated_depsgraph_get(); dg.update(); P = []; A = {o.name for o in O}
        for i in dg.object_instances:
            o = i.parent if i.is_instance else i.object
            if o and o.original.name in A and i.object.type in ('MESH', 'CURVE'): P += [i.matrix_world @ Vector(c) for c in i.object.bound_box]
        return P
    def kur(s, O, yon=(1, -1.4, .8), yakin=1., hedef=None):
        P = s.kutu(O); d = Vector(yon).normalized(); R = (-d).to_track_quat('-Z', 'Y').to_matrix(); c = s.kam.data; oran = s.sc.render.resolution_y / s.sc.render.resolution_x; tx = math.tan(c.angle_x / 2) if oran <= 1 else math.tan(c.angle / 2); ty = tx * oran
        o = Vector(hedef) if hedef is not None else (Vector([min(p[k] for p in P) for k in range(3)]) + Vector([max(p[k] for p in P) for k in range(3)])) / 2; u = 0.
        for p in P: q = R.inverted() @ (p - o); u = max(u, q.z + abs(q.x) / tx, q.z + abs(q.y) / ty)
        s.kam.location = o + d * u * 1.06 / yakin; s.kam.rotation_euler = R.to_euler(); Z = Matrix.Rotation(math.atan2(d.x, -d.y), 3, 'Z')
        for l, m in s.isik: l.rotation_euler = (Z @ m).to_euler()
    def cek(s, yol, O=None, yon=(1, -1.4, .8), yakin=1., hedef=None, yalniz=None):
        eski = [(o, o.hide_render) for o in s.sc.objects if yalniz and o.type in ('MESH', 'CURVE')]; [setattr(o, 'hide_render', o not in yalniz) for o, _ in eski]
        if O: s.kur(O, yon, yakin, hedef)
        s.sc.render.filepath = os.path.abspath(yol); bpy.ops.render.render(write_still=True); [setattr(o, 'hide_render', h) for o, h in eski]; return yol
