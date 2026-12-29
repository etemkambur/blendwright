# -*- coding: utf-8 -*-
"""Birden cok nesne tek malzemede: atlas (her yuzey kendi yerini alir) ve palet (her malzeme bir renk karesi; pisirme yok).

    oran = atlas_uv([a, b, c], 2048, agirlik={'a': 1.5}); D = atlas_pisir([a, b, c], kurucu, klasor, 'Ad', 2048)
    palet_uv([lod0, lod1], klasor, 'Ad')                   # dokusuz, duz renkli modeli tek malzemeye indirir"""
import bpy, os, numpy as np
from malzeme import *
from pisir_malzeme import *
from pisir_malzeme import _birles
def atlas_uv(O, px=2048, agirlik=None):
    """Nesnelerin acik UV'lerini tek 0-1 karede toplar; piksel/m hepsinde esit, agirlik ile yakindan gorulene cok yer verilir."""
    p = pay_px(px); [x.select_set(False) for x in bpy.context.view_layer.objects]
    for o in O:
        o.select_set(True); me = o.data; U = np.array([d.uv[:] for d in me.uv_layers.active.data]); u = y = 0.
        H = gizliler(o)                                          # cokmus yuz paketlenirse her biri ayri ada sayilir, boslugu yer yer: secim disi kalir
        for f in me.polygons:
            if not H[f.index]: q = U[list(f.loop_indices)]; x = np.roll(q, -1, 0); u += abs((q[:, 0] * x[:, 1] - x[:, 0] * q[:, 1]).sum()) / 2; y += f.area
        k = (y / u) ** .5 * (agirlik or {}).get(o.name, 1.); me.uv_layers.active.data.foreach_set('uv', (U * k * .2).astype(np.float32).ravel())
        me.vertices.foreach_set('select', np.zeros(len(me.vertices), bool)); me.edges.foreach_set('select', np.zeros(len(me.edges), bool)); me.polygons.foreach_set('select', H == 0)
    bpy.context.view_layer.objects.active = O[0]; bpy.context.tool_settings.mesh_select_mode = (False, False, True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.uv.select_all(action='SELECT')
    bpy.ops.uv.pack_islands(rotate=True, margin_method='FRACTION', margin=(p + 1) / px, shape_method='CONCAVE'); bpy.ops.object.mode_set(mode='OBJECT'); [cokert(o) for o in O]
    ust = np.zeros((px, px), np.uint8)
    for o in O: ust += uv_maske(o, px)
    y = {o.name: round(doku_boyu(o, 1.)[0] ** -1 * px) for o in O}; print('ATLAS doluluk %%%.0f, nesneler arasi binen piksel %d, piksel/m %s' % (100 * (ust > 0).mean(), (ust > 1).sum(), y)); return y
def atlas_pisir(O, kur, klasor, ad, px=2048, ornek=8, ag_ornek=96, normal=True):
    """kur(nesne, harita): nesnenin malzemelerini kurar. Hepsi ayni goruntulere sirayla yazilir; ilki temizler."""
    h = None; H = None
    for i, o in enumerate(O): h = ag_haritasi(o, px, ag_ornek, ad='AG_' + ad, temizle=i == 0, im=h)
    for i, o in enumerate(O): kur(o, h); H = pisir_hepsi(o, h, klasor, ad, px, ornek, normal, hedefler=H, temizle=i == 0, kaydet=i == len(O) - 1)
    return H
def palet_uv(O, klasor, ad, kare=8, hucre=8):
    """Her malzeme yuvasi bir renk karesi. Base + Maske paletini yazar, butun yuzleri kare ortasina toplar, yuvalari tek malzemeye indirir. Unity: Filter Point, mipmap kapali, sikistirma yok."""
    A = []; px = kare * hucre; B = np.zeros((px, px, 4), np.float32); B[..., 3] = 1; M = np.zeros((px, px, 4), np.float32); M[..., 1] = 1; os.makedirs(klasor, exist_ok=True)
    for o in O:
        for s in o.material_slots:
            if s.material not in A: A.append(s.material)
    assert len(A) <= kare * kare, 'palette yer yok'
    for i, m in enumerate(A):
        b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); x, y = i % kare * hucre, i // kare * hucre; c = b.inputs['Base Color'].default_value; B[y:y + hucre, x:x + hucre, :3] = np.array(srgb(c)) / 255; M[y:y + hucre, x:x + hucre, 0] = b.inputs['Metallic'].default_value; M[y:y + hucre, x:x + hucre, 3] = 1 - b.inputs['Roughness'].default_value
    for e, d, r in (('Base', B, True), ('Maske', M, False)):
        im = goruntu(ad + '_' + e, px, r, alfa=True); im.alpha_mode = 'CHANNEL_PACKED'; bas(im, d); yaz(im, os.path.join(klasor, '%s_%s.png' % (ad, e)))
    m = pismis(ad, klasor)
    for n in m.node_tree.nodes:
        if n.type == 'TEX_IMAGE': n.interpolation = 'Closest'
    for o in O:
        k = [A.index(s.material) for s in o.material_slots]; me = o.data
        if not me.uv_layers: me.uv_layers.new(name='UVMap')
        U = me.uv_layers.active.data
        for f in me.polygons:
            i = k[f.material_index]; uv = ((i % kare + .5) / kare, (i // kare + .5) / kare)
            for l in f.loop_indices: U[l].uv = uv
            f.material_index = 0
        me.materials.clear(); me.materials.append(m); [setattr(f, 'material_index', 0) for f in me.polygons]
    print('PALET %s: %d malzeme -> 1, %d px' % (ad, len(A), px)); return m
def fbx(O, yol):
    """Durgun model: Unity 6'da eksen duz gelir. Dokular ayri verilir, FBX'e gomulmez."""
    [x.select_set(False) for x in bpy.context.view_layer.objects]; [o.select_set(True) for o in O]; bpy.context.view_layer.objects.active = O[0]
    bpy.ops.export_scene.fbx(filepath=yol, use_selection=True, object_types={'MESH'}, axis_forward='-Z', axis_up='Y', bake_space_transform=True, apply_scale_options='FBX_SCALE_UNITS', mesh_smooth_type='OFF', use_tspace=False, path_mode='STRIP', embed_textures=False, add_leaf_bones=False)
