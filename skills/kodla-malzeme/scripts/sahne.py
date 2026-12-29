# -*- coding: utf-8 -*-
"""Tarafsiz malzeme onizlemesi (isik duzeni degil): isik dunyadan gelir, lamba yok, nesne boyundan bagimsiz.

    S = Sahne(klasor, px=480); S.bak(nesneler, yon=(1,-1.6,.6)); S.cek('ad')"""
import bpy, os, math, numpy as np, time
from mathutils import Vector
def gpu():
    """Varsa OptiX; yoksa islemci. Ayar yalniz bu surecte gecerli."""
    p = bpy.context.preferences.addons['cycles'].preferences
    try:
        p.compute_device_type = 'OPTIX'; p.get_devices()
        for d in p.devices: d.use = d.type == 'OPTIX'
        if any(d.use for d in p.devices): bpy.context.scene.cycles.device = 'GPU'; return True
    except TypeError: pass
    return False
class Sahne:
    def __init__(s, klasor, px=480, ornek=48, gorunum='Khronos PBR Neutral', zemin=(.16, .165, .175)):
        s.k = klasor; os.makedirs(klasor, exist_ok=True); s.sc = c = bpy.context.scene; c.render.engine = 'CYCLES'; print('ekran karti' if gpu() else 'islemci'); c.cycles.samples = ornek; c.cycles.use_denoising = True; c.cycles.max_bounces = c.cycles.transmission_bounces = c.cycles.transparent_max_bounces = 14; c.render.resolution_x = c.render.resolution_y = px; c.render.resolution_percentage = 100
        c.view_settings.view_transform = gorunum; c.view_settings.look = 'None'; c.render.film_transparent = False
        cd = bpy.data.cameras.new('onizleme'); s.kam = bpy.data.objects.new('onizleme', cd); c.collection.objects.link(s.kam); c.camera = s.kam; cd.lens = 85; cd.clip_start = .001; cd.clip_end = 200
        w = c.world = bpy.data.worlds.new('onizleme'); t = w.node_tree; n = t.nodes; L = t.links.new; n.clear(); g = n.new('ShaderNodeTexCoord').outputs['Generated']
        s.don = n.new('ShaderNodeVectorRotate'); s.don.rotation_type = 'Z_AXIS'; L(g, s.don.inputs['Vector']); v = s.don.outputs[0]; top = None
        def topla(a, b):
            if a is None: return b
            m = n.new('ShaderNodeMath'); m.operation = 'ADD'; L(a, m.inputs[0]); L(b, m.inputs[1]); return m.outputs[0]
        for yon, ic, dis, guc in (((-.75, -.55, .75), .90, .80, 5.2), ((.95, -.25, .35), .93, .86, 2.4), ((.35, .9, .55), .90, .80, 3.2), ((0, 0, -1), 1., -.2, .09), ((0, 0, 1), 1., -.6, .30)):      # yumusak daireler: ana, yan, arka, zemin, gok
            d = n.new('ShaderNodeVectorMath'); d.operation = 'DOT_PRODUCT'; L(v, d.inputs[0]); d.inputs[1].default_value = Vector(yon).normalized(); m = n.new('ShaderNodeMapRange'); m.interpolation_type = 'SMOOTHSTEP'; L(d.outputs['Value'], m.inputs[0])
            for i, x in enumerate((dis, ic, 0., guc)): m.inputs[i + 1].default_value = x
            top = topla(top, m.outputs[0])
        def cam_isini(lp):
            """yalniz camdan gecip gelen isin: arkasinda isik kuresi degil zemin gorunsun"""
            e = n.new('ShaderNodeMath'); e.operation = 'LESS_THAN'; L(topla(lp.outputs['Diffuse Depth'], lp.outputs['Glossy Depth']), e.inputs[0]); e.inputs[1].default_value = .5; k = n.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; L(lp.outputs['Is Transmission Ray'], k.inputs[0]); L(e.outputs[0], k.inputs[1]); return k.outputs[0]
        lp = n.new('ShaderNodeLightPath'); mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L(topla(lp.outputs['Is Camera Ray'], cam_isini(lp)), mx.inputs[0]); L(top, mx.inputs[6]); mx.inputs[7].default_value = (*zemin, 1); bg = n.new('ShaderNodeBackground'); L(mx.outputs[2], bg.inputs[0]); o = n.new('ShaderNodeOutputWorld'); L(bg.outputs[0], o.inputs[0])
    def bak(s, O, yon=(1., -1.6, .7), pay=1.12, hedef=None, en=None):
        """O nesnelerini kadraja sigdirir. hedef + en: yakin kadraj (m)."""
        s.O = O = O if isinstance(O, (list, tuple)) else [O]; bpy.context.view_layer.update(); P = np.array([(o.matrix_world @ Vector(k))[:] for o in O for k in o.bound_box]); d = Vector(yon).normalized(); r = (-d).to_track_quat('-Z', 'Y'); s.kam.rotation_euler = r.to_euler()
        h = Vector(hedef) if hedef else Vector((P.min(0) + P.max(0)) / 2); X, Y = r @ Vector((1, 0, 0)), r @ Vector((0, 1, 0)); Q = P - np.array(h); e = en or 2 * max(np.abs(Q @ np.array(X)).max(), np.abs(Q @ np.array(Y)).max()) * pay
        s.kam.location = h + d * (e / 2 / math.tan(s.kam.data.angle / 2)); s.don.inputs['Angle'].default_value = -math.atan2(d.x, -d.y)      # isik kamerayla doner
        for o in s.sc.objects:
            if o.type == 'MESH': o.hide_render = o not in O
    def cek(s, ad):
        t = time.time(); f = os.path.join(s.k, ad + '.png'); s.sc.render.filepath = f; bpy.ops.render.render(write_still=True); print('cekildi', ad, '%.1f sn' % (time.time() - t)); return f
    def ham(s, on=True):
        """Isiksiz bakis: maske ve renk denetimi icin (Emission malzemeyle)"""
        s.sc.view_settings.view_transform = 'Standard' if on else 'Khronos PBR Neutral'; s.sc.cycles.use_denoising = not on
