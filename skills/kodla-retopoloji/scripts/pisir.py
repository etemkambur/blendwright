# -*- coding: utf-8 -*-
"""Yuksek -> dusuk normal ve AO pisirme, noktaya gore sisen kafes, piksel denetimi. Cycles; oteki nesneler render'dan gizlenir.
EN: High-to-low normal and AO bake with a per-vertex inflated cage and pixel checks (Cycles; other objects are hidden from render).

    R = hepsi(low, high, klasor, 'Ad', boy=2048, uzak=lod1)   # ucgenler, pisirir, denetler, Ad_normal.png (16 bit) + Ad_ao.png (yari boy) yazar
    R = hepsi(..., renk='Renk')                               # + Ad_basecolor.png: high'in renk niteligi / high's colour attribute (istege bagli / optional)
    fbx_yaz(yol, [lod0, lod1])                                # oyun FBX'i / game FBX
Malzemeye normal (renk verildiyse taban rengi de) baglanir; AO Unity'de Occlusion yuvasina gider.
EN: hepsi returns a list of problems. It TRIANGULATES low (and uzak = the far LOD) and replaces their materials; export those same meshes.
The normal map (and base colour, if renk is given) is connected to the material; AO goes into Unity's Occlusion slot."""
import bpy, numpy as np, os
from mathutils.bvhtree import BVHTree
def ucgenle(o):
    import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=bm.faces, quad_method='SHORT_EDGE'); bm.to_mesh(o.data); bm.free(); o.data.shade_smooth()
def kafes(low, high, taban=None, carp=1.25, tavan=None):
    """Noktaya gore sisirilmis kafes: form nerede disari tasiyorsa orada o kadar buyur. Sabit pay ya form icinde kalir (koyu leke) ya komsu parmaga girer."""
    olc = np.linalg.norm(np.ptp(np.array([v.co[:] for v in low.data.vertices]), axis=0)) / 2.; taban = taban or .0015 * olc; tavan = tavan or .03 * olc
    V = [v.co.copy() for v in low.data.vertices]; P = [tuple(p.vertices) for p in low.data.polygons]; b = BVHTree.FromPolygons(V, P); g = np.full(len(V), taban)
    for v in high.data.vertices:
        q, n, i, _ = b.find_nearest(v.co, tavan)
        if q is None: continue
        d = (v.co - q).dot(n)
        if d > 0 and v.normal.dot(n) > .2:
            for k in P[i]: g[k] = max(g[k], min(d * carp + taban, tavan))
    kom = [[] for _ in V]; [(kom[a].append(c), kom[c].append(a)) for a, c in (e.vertices for e in low.data.edges)]
    for _ in range(2): g = np.array([max(g[i], np.mean(g[kom[i]])) for i in range(len(V))])
    K = low.copy(); K.data = low.data.copy(); K.name = low.name + '_kafes'; bpy.context.scene.collection.objects.link(K); N = [v.normal.copy() for v in low.data.vertices]
    for v, n, x in zip(K.data.vertices, N, g): v.co += n * float(x)
    print('kafes: ort %.1f mm, en cok %.1f mm' % (g.mean() * 1000, g.max() * 1000)); K.hide_render = True; return K
def temizle(im, ao=None):
    """Karsiligi olmayan piksel (isin arka yuze carpti: mavi < 0.5) duz normale cekilir. Donen: temizlenen oran."""
    w, h = im.size; a = np.array(im.pixels[:], dtype=np.float32).reshape(h, w, -1); k = a[..., 2] < .5; m = k.copy()
    for _ in range(3): m[1:] |= m[:-1].copy(); m[:-1] |= m[1:].copy(); m[:, 1:] |= m[:, :-1].copy(); m[:, :-1] |= m[:, 1:].copy()
    a[m, 0] = a[m, 1] = .5; a[m, 2] = 1; im.pixels.foreach_set(a.ravel()); im.update(); return m.mean(), k
def hedef(o, ad, boy, kayan):
    im = bpy.data.images.new(ad, boy, boy, alpha=False, float_buffer=kayan); im.colorspace_settings.name = 'Non-Color'
    for s in o.material_slots:
        nt = s.material.node_tree; n = nt.nodes.new('ShaderNodeTexImage'); n.image = im; [setattr(x, 'select', False) for x in nt.nodes]; n.select = True; nt.nodes.active = n
    return im
def pisir(low, high, tip, boy, ornek=1, pay=None, ad=None, kf=None, ext=0.):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = ornek; sc.cycles.use_denoising = False; pay = pay or max(4, boy // 256)
    for x in sc.objects: x.hide_render = x not in (low, high); x.select_set(False)
    high.hide_set(False); low.hide_set(False); high.select_set(True); low.select_set(True); bpy.context.view_layer.objects.active = low
    im = hedef(low, ad or tip, boy, tip == 'NORMAL'); ek = dict(cage_object=kf.name) if kf else {}
    bpy.ops.object.bake(type=tip, use_selected_to_active=True, use_cage=True, cage_extrusion=ext, max_ray_distance=0, margin=pay, use_clear=True, target='IMAGE_TEXTURES', margin_type='EXTEND', **ek, **(dict(normal_space='TANGENT', normal_r='POS_X', normal_g='POS_Y', normal_b='POS_Z') if tip == 'NORMAL' else {}))
    return im
def yaz(im, yol, bit='8'):
    s = bpy.context.scene; f = s.render.image_settings; eski = (f.file_format, f.color_depth, f.color_mode); f.file_format = 'PNG'; f.color_depth = bit; f.color_mode = 'RGB'
    im.filepath_raw = yol; im.file_format = 'PNG'; im.save(filepath=yol); f.file_format, f.color_mode, f.color_depth = eski[0], eski[2], eski[1]      # sonraki goruntu 16 bit cikmasin
def uv_maske(o, boy):
    """UV adalarinin kapladigi pikseller. Bake zemini normalde duz mavi, AO'da siyah oldugu icin doluluk renkten anlasilmaz."""
    U = np.array([d.uv[:] for d in o.data.uv_layers.active.data]) * boy; M = np.zeros((boy, boy), bool)
    for f in o.data.polygons:
        q = U[list(f.loop_indices)]
        for a, b, c in ((q[0], q[k], q[k + 1]) for k in range(1, len(q) - 1)):
            lo = np.floor(np.min((a, b, c), 0)).astype(int).clip(0, boy - 1); hi = np.ceil(np.max((a, b, c), 0)).astype(int).clip(1, boy); X, Y = np.meshgrid(np.arange(lo[0], hi[0]) + .5, np.arange(lo[1], hi[1]) + .5)
            k = [(r[0] - p[0]) * (Y - p[1]) - (r[1] - p[1]) * (X - p[0]) for p, r in ((a, b), (b, c), (c, a))]; M[lo[1]:hi[1], lo[0]:hi[0]] |= (np.min(k, 0) >= 0) | (np.max(k, 0) <= 0)
    return M
def bake_denetle(im, tip, dolu):
    a = np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], -1)[..., :3]; S = []
    if tip == 'NORMAL':
        z = a[..., 2]; ters = (dolu & (z < .5)).sum(); egik = (dolu & (z < .75)).sum(); n = a[dolu] * 2 - 1; print('NORMAL: dolu %%%.0f, ortalama egim %.1f derece, mavi<0.5 %d piksel, <0.75 %%%.2f' % (100 * dolu.mean(), np.degrees(np.arccos(np.clip(n[:, 2] / np.maximum(np.linalg.norm(n, axis=1), 1e-6), -1, 1))).mean(), ters, 100 * egik / dolu.sum()))
        if ters > dolu.sum() * .01: S.append('ters bakan piksel %%%.2f' % (100 * ters / dolu.sum()))
    else:
        v = a[..., 0]; print('AO: ortalama %.2f, <0.1 %%%.1f' % (v[dolu].mean(), 100 * (v[dolu] < .1).mean()))
        if (v[dolu] < .1).mean() > .05: S.append('AO\'da genis siyah alan')
    print('   ' + ('BAKE SORUN YOK' if not S else 'BAKE SORUN: ' + ' | '.join(S))); return S

def pisir_renk(low, high, klasor, ad, boy=2048, nitelik='Renk', kf=None, ornek=4):
    """high'in renk niteligini low'un UV'sine pisirir: Ad_basecolor.png (sRGB, 8 bit). high degismez (gecici kopyasi kullanilir). Donen: goruntu.
    EN: bakes high's colour attribute `nitelik` onto low's UVs through an Emission material on a temporary copy of high; high is not changed."""
    assert nitelik in high.data.color_attributes, 'renk niteligi yok / no colour attribute on high: %s' % nitelik
    sc = bpy.context.scene; h = high.copy(); h.data = high.data.copy(); sc.collection.objects.link(h)
    e = bpy.data.materials.new('E_' + ad)
    if not e.node_tree: e.use_nodes = True
    t = e.node_tree; a = t.nodes.new('ShaderNodeAttribute'); a.attribute_name = nitelik; em = t.nodes.new('ShaderNodeEmission')
    t.links.new(a.outputs['Color'], em.inputs['Color']); t.links.new(em.outputs[0], next(x for x in t.nodes if x.type == 'OUTPUT_MATERIAL').inputs['Surface'])
    h.data.materials.clear(); h.data.materials.append(e); h.data.polygons.foreach_set('material_index', np.zeros(len(h.data.polygons), np.int32))
    if 'C_' + ad in bpy.data.images: bpy.data.images.remove(bpy.data.images['C_' + ad])
    im = bpy.data.images.new('C_' + ad, boy, boy, alpha=False)
    for s in low.material_slots:
        nt = s.material.node_tree; n = nt.nodes.new('ShaderNodeTexImage'); n.image = im; [setattr(x, 'select', False) for x in nt.nodes]; n.select = True; nt.nodes.active = n
    own = kf or kafes(low, high); sc.render.engine = 'CYCLES'; sc.cycles.samples = ornek
    for x in sc.objects: x.hide_render = x not in (low, h); x.select_set(False)
    h.hide_set(False); low.hide_set(False); h.select_set(True); low.select_set(True); bpy.context.view_layer.objects.active = low
    bpy.ops.object.bake(type='EMIT', use_selected_to_active=True, use_cage=True, cage_object=own.name, margin=max(4, boy // 256), use_clear=True, target='IMAGE_TEXTURES', margin_type='EXTEND')
    yaz(im, os.path.join(klasor, ad + '_basecolor.png'))
    me = h.data; bpy.data.objects.remove(h); bpy.data.meshes.remove(me); bpy.data.materials.remove(e)
    if kf is None: bpy.data.objects.remove(own)
    print('RENK: %s_basecolor.png pisirildi / base colour baked' % ad)
    return im
def fbx_yaz(yol, nesneler, gom=False):
    """Oyun FBX'i: yalniz verilen ag nesneleri, tegetlerle. gom=True dokulari FBX'e gomer.
    EN: game FBX of the given mesh objects only, with tangents (FBX_SCALE_ALL, face smoothing, default axes -Z forward / Y up). gom=True embeds textures;
    otherwise they are copied next to the FBX (a <name>.fbm folder for packed images). Hide state of the objects is cleared."""
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in nesneler: o.hide_set(False); o.hide_viewport = False; o.select_set(True)
    bpy.context.view_layer.objects.active = nesneler[0]
    bpy.ops.export_scene.fbx(filepath=yol, use_selection=True, object_types={'MESH'}, apply_scale_options='FBX_SCALE_ALL', mesh_smooth_type='FACE', use_tspace=True, path_mode='COPY', embed_textures=gom)
def hepsi(low, high, klasor, ad, boy=2048, ao_ornek=48, uzak=None, renk=None):
    """low: UV'si acik oyun agi. Agi UCGENLER ve malzemesini degistirir: Unity'ye ayni ucgenli ag gitmeli. uzak: LOD1; o da ucgenlenir, ayni malzemeyi alir. Donen: sorun listesi.
    renk: high'daki renk niteliginin adi (or. 'Renk'); verilirse Ad_basecolor.png de pisirilir. None (varsayilan): yalniz normal + AO.
    EN: low must have UVs. renk = name of a colour attribute on high; if given the base colour is baked too. ao_ornek = AO samples."""
    for x in ('N_' + ad, 'A_' + ad):
        if x in bpy.data.images: bpy.data.images.remove(bpy.data.images[x])
    high.data.shade_smooth(); ucgenle(low); m = bpy.data.materials.new('B_' + ad)
    if uzak: ucgenle(uzak)
    for x in (low, uzak):
        if x: x.data.materials.clear(); x.data.materials.append(m)
    if not m.node_tree: m.use_nodes = True                                    # 5.x'te hazir gelir, 6.0'da kalkiyor
    kf = kafes(low, high); S = []
    n = pisir(low, high, 'NORMAL', boy, 1, ad='N_' + ad, kf=kf); S += bake_denetle(n, 'NORMAL', uv_maske(low, boy)); print('   karsiliksiz piksel duz normale cekildi: %%%.2f' % (100 * temizle(n)[0])); yaz(n, os.path.join(klasor, ad + '_normal.png'), '16')
    o = pisir(low, high, 'AO', boy // 2, ao_ornek, ad='A_' + ad, kf=kf); S += bake_denetle(o, 'AO', uv_maske(low, boy // 2)); yaz(o, os.path.join(klasor, ad + '_ao.png'))
    t = m.node_tree; b = next(x for x in t.nodes if x.type == 'BSDF_PRINCIPLED'); T = {x.image.name: x for x in t.nodes if x.type == 'TEX_IMAGE'}; nm = t.nodes.new('ShaderNodeNormalMap')
    t.links.new(T['N_' + ad].outputs[0], nm.inputs['Color']); t.links.new(nm.outputs[0], b.inputs['Normal'])
    if renk:
        c = pisir_renk(low, high, klasor, ad, boy, renk, kf=kf); x = next(n for n in t.nodes if n.type == 'TEX_IMAGE' and n.image == c)
        t.links.new(x.outputs[0], b.inputs['Base Color'])
    bpy.data.objects.remove(kf); return S
