# -*- coding: utf-8 -*-
"""Tel kafes ve form | duz ag | dokulu ag karsilastirmasi. Sahneyi degistirir: .blend'i kaydettikten SONRA cagir.

    G = Goruntu(klasor, form); G.tel(lod0, 'lod0'); G.kiyas(form, lod0, 'Ad', 'kiyas')
Hazir kadraj: on arka yan ust alt. Yakin kadraj: G.kadraj['el'] = (yon, hedef, genislik) ; yon: kameranin durdugu taraf.

EN: wire images and form | flat mesh | textured mesh comparison. Changes the scene: call AFTER saving the .blend.
    G = Goruntu(folder, form); G.tel(lod0, 'wire'); G.kiyas(form, lod0, 'Name', 'compare')   # 'Name' = the prefix hepsi used
Ready framings: on (front), arka (back), yan (side), ust (top), alt (bottom). Own framing: G.kadraj['hand'] = (camera direction, target, width).
This is NOT the Goruntu class of blendwright:sculpt's sahne.py, which has another constructor and method (cek). Do not import both.
"""
import bpy, os, math, numpy as np
from mathutils import Vector, Matrix
class Goruntu:
    def __init__(s, klasor, o, px=800):
        s.k = klasor; os.makedirs(klasor, exist_ok=True); s.px = px; P = np.array([v.co[:] for v in o.data.vertices]); s.orta = (P.min(0) + P.max(0)) / 2; s.boy = float(np.ptp(P, axis=0).max()) * 1.08; s.sc = sc = bpy.context.scene
        s.kadraj = {n: (y, s.orta, s.boy) for n, y in dict(on=(0, -1, .02), arka=(0, 1, .02), yan=(1, -.02, 0), ust=(.3, -.5, 1), alt=(.3, -.5, -1)).items()}
        cd = bpy.data.cameras.new('k'); s.kam = bpy.data.objects.new('k', cd); sc.collection.objects.link(s.kam); sc.camera = s.kam; cd.type = 'ORTHO'; cd.clip_end = 100
        sc.world = bpy.data.worlds.new('w'); sc.world.color = (.05, .055, .065); sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x = sc.render.resolution_y = px; sc.render.resolution_percentage = 100; s.isik = []
    def bak(s, n):
        d, h, g = s.kadraj[n]; d = Vector(d).normalized(); s.kam.location = Vector(h) + d * s.boy * 3; s.kam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); s.kam.data.ortho_scale = g
        R = Matrix.Rotation(math.atan2(d.x, -d.y), 3, 'Z'); [setattr(o, 'rotation_euler', (R @ m).to_euler()) for o, m in s.isik]; return g   # isik kamerayla doner: arkadan bakinca karanlik kalmaz
    def cek(s):
        f = os.path.join(s.k, '_gecici.png'); s.sc.render.filepath = f; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(f); a = np.array(im.pixels[:], dtype=np.float32).reshape(s.px, s.px, -1)[..., :3]; bpy.data.images.remove(im); os.remove(f); return a
    def yaz(s, satirlar, ad):
        g = max(len(r) for r in satirlar); bos = np.zeros((s.px, s.px, 3), np.float32); T = np.vstack([np.hstack(r + [bos] * (g - len(r))) for r in satirlar[::-1]]); k = max(1, math.ceil(max(T.shape[:2]) / 3600)); T = T[::k, ::k]; h, w = T.shape[:2]
        im = bpy.data.images.new(ad, w, h); im.pixels.foreach_set(np.dstack([T, np.ones((h, w), np.float32)]).ravel()); im.filepath_raw = os.path.join(s.k, ad + '.png'); im.file_format = 'PNG'; im.save(); print('goruntu', im.filepath_raw)
    def yalniz(s, *O):
        for x in s.sc.objects: x.hide_render = x.type == 'MESH' and x not in O
    def tel(s, o, ad, *kad, kol=3):
        """Kopya uzerinde calisir. Ucgenlenmemis agi ver."""
        sc = s.sc; A = o.copy(); A.data = o.data.copy(); B = o.copy(); B.data = o.data.copy(); m = B.modifiers.new('w', 'WIREFRAME'); m.use_even_offset = False
        for x, r in ((A, (.8, .5, .3, 1)), (B, (.02, .02, .03, 1))): sc.collection.objects.link(x); k = bpy.data.materials.new('t'); k.diffuse_color = r; x.data.materials.clear(); x.data.materials.append(k)
        s.yalniz(A, B); sc.render.engine = 'BLENDER_WORKBENCH'; h = sc.display.shading; h.light = 'STUDIO'; h.color_type = 'MATERIAL'; sc.display.render_aa = '8'; I = []
        for n in kad or s.kadraj: m.thickness = s.bak(n) * .0021; I.append(s.cek())
        s.yaz([I[i:i + kol] for i in range(0, len(I), kol)], ad); [bpy.data.objects.remove(x) for x in (A, B)]
    def kiyas(s, form, low, doku, ad, *kad):
        """Her satir bir kadraj: form | haritasiz ag | normal + AO'lu ag. doku: pisir.hepsi'nin yazdigi ad (<doku>_normal.png)."""
        sc = s.sc; sc.render.engine = 'BLENDER_EEVEE'; sc.eevee.taa_render_samples = 16; O = []
        if not s.isik:
            for g, e in (((55, 0, 40), 3.2), ((65, 0, -60), 1.), ((-60, 0, 170), 2.)): l = bpy.data.lights.new('l', 'SUN'); l.energy = e; o = bpy.data.objects.new('l', l); o.rotation_euler = [math.radians(v) for v in g]; sc.collection.objects.link(o); s.isik.append((o, o.rotation_euler.to_matrix()))
        for i, k in enumerate((form, low, low)):
            o = k.copy(); o.data = k.data.copy(); sc.collection.objects.link(o); m = bpy.data.materials.new('k%d' % i); o.data.materials.clear(); o.data.materials.append(m); o.data.shade_smooth(); O.append(o)
            if not m.node_tree: m.use_nodes = True
            t = m.node_tree; b = next(x for x in t.nodes if x.type == 'BSDF_PRINCIPLED'); R = (.45, .28, .19); b.inputs['Base Color'].default_value = (*R, 1); b.inputs['Roughness'].default_value = .5
            if i == 2:
                D = []
                for e in ('_normal.png', '_ao.png'): x = t.nodes.new('ShaderNodeTexImage'); x.image = bpy.data.images.load(os.path.join(s.k, doku + e)); x.image.colorspace_settings.name = 'Non-Color'; D.append(x)
                n = t.nodes.new('ShaderNodeNormalMap'); t.links.new(D[0].outputs[0], n.inputs['Color']); t.links.new(n.outputs[0], b.inputs['Normal'])
                c = t.nodes.new('ShaderNodeVectorMath'); c.operation = 'MULTIPLY'; c.inputs[1].default_value = R; t.links.new(D[1].outputs[0], c.inputs[0]); t.links.new(c.outputs[0], b.inputs['Base Color'])
        T = []
        for n in kad or s.kadraj:
            s.bak(n); r = []
            for o in O: s.yalniz(o); r.append(s.cek())
            T.append(r)
        s.yaz(T, ad); [bpy.data.objects.remove(o) for o in O]
