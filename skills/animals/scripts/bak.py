# -*- coding: utf-8 -*-
"""Dar kadrajli gorsel tablosu. kip: 'gri' (oyuklar belirgin), 'siluet' (duz siyah), 'renk' (Eevee, malzemeli).

    b = Bak(klasor, px=520); b.tablo('ad', [[('yan', 'gri'), ('yan', 'siluet')], [...]], nesneler)
    b.kadraj['yuz'] = (kameranin durdugu yon, hedef, genislik)"""
import bpy, os, math, numpy as np
from mathutils import Vector, Matrix, Euler
class Bak:
    def __init__(s, klasor, px=520, orta=(0, .3, .85), gen=2.5):
        s.k = klasor; os.makedirs(klasor, exist_ok=True); s.px = px; o = Vector(orta); s.kadraj = {n: (y, o, gen) for n, y in dict(yan=(1, 0, .02), on=(0, -1, .03), arka=(0, 1, .1), ust=(.01, -.05, 1), uc=(.75, -1, .35), uca=(.75, 1, .4), alt=(.5, -.5, -.8)).items()}
        sc = s.sc = bpy.context.scene; cd = bpy.data.cameras.new('bk'); s.kam = bpy.data.objects.new('bk', cd); sc.collection.objects.link(s.kam); cd.type = 'ORTHO'; cd.clip_end = 200; s.isik = []
    def _isik(s):
        for g, e, a in (((52, 0, 38), 2.6, 12), ((65, 0, -60), .8, 30), ((-62, 0, 165), 2.0, 15)):
            l = bpy.data.lights.new('bl', 'SUN'); l.energy = e; l.angle = math.radians(a); o = bpy.data.objects.new('bl', l); s.sc.collection.objects.link(o); s.isik.append((o, Euler([math.radians(v) for v in g]).to_matrix()))
    def cek(s, kad, kip, O):
        sc = s.sc; sc.camera = s.kam; d, h, g = s.kadraj[kad]; d = Vector(d).normalized(); s.kam.location = Vector(h) + d * 20; s.kam.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); s.kam.data.ortho_scale = g; r = sc.render; r.resolution_x = r.resolution_y = s.px; r.resolution_percentage = 100; r.image_settings.file_format = 'PNG'; r.image_settings.color_depth = '8'; sc.view_settings.view_transform = 'Standard'; r.film_transparent = False
        if not sc.world: sc.world = bpy.data.worlds.new('w')
        w = sc.world; w.use_nodes = True; bg = next(x for x in w.node_tree.nodes if x.type == 'BACKGROUND').inputs[0]
        if kip == 'renk':
            if not s.isik: s._isik()
            R = Matrix.Rotation(math.atan2(d.x, -d.y), 3, 'Z')
            for o, m in s.isik: o.rotation_euler = (R @ m).to_euler()
            bg.default_value = (.24, .27, .31, 1); r.engine = 'BLENDER_EEVEE'; sc.eevee.taa_render_samples = 24
        else:
            r.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sc.display.render_aa = '8'; sil = kip == 'siluet'; sh.light = 'FLAT' if sil else 'STUDIO'; sh.color_type = 'SINGLE'; sh.single_color = (.01,) * 3 if sil else (.68,) * 3; sh.show_cavity = not sil; sh.cavity_type = 'BOTH'; sh.background_type = 'VIEWPORT'; sh.background_color = (.75,) * 3 if sil else (.11, .115, .13)
        for x in sc.objects:
            if x.type in ('MESH', 'ARMATURE', 'CURVES'): x.hide_render = x not in O
        f = os.path.join(s.k, '_g%d.png' % os.getpid()); r.filepath = f; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(f, check_existing=False); a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); a = a.reshape(s.px, s.px, -1)[..., :3]; bpy.data.images.remove(im); os.remove(f); return a
    def yaz(s, T, ad):
        g = max(len(r) for r in T); bos = np.zeros_like(T[0][0]); M = np.vstack([np.hstack(r + [bos] * (g - len(r))) for r in T[::-1]]); h, w = M.shape[:2]; im = bpy.data.images.new(ad, w, h); im.pixels.foreach_set(np.dstack([M, np.ones((h, w), np.float32)]).ravel()); im.filepath_raw = os.path.join(s.k, ad + '.png'); im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)
    def tablo(s, ad, satirlar, O): s.yaz([[s.cek(k, kip, O) for k, kip in r] for r in satirlar], ad)
