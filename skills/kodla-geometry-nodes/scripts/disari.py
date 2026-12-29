# -*- coding: utf-8 -*-
"""Oyuna cikis: hazirla (ucgenle, UV/renk denetimi) -> fbx_yaz -> geri_oku (ayni surecte kiyas). unity_yaz: ornekleri nokta listesi olarak verir."""
import bpy, bmesh, math, json, os, numpy as np
from mathutils import Matrix, Vector
def denetim(o, uv=True, kapali=False):
    """Sayilar + SORUN listesi. kapali=True: acik kenar ve ters yuz (eksi hacim) sorun sayilir."""
    me = o.data; me.calc_loop_triangles(); T = np.array([t.loops[:] for t in me.loop_triangles]).reshape(-1, 3); V = np.array([v.co[:] for v in me.vertices]); s = []; bm = bmesh.new(); bm.from_mesh(me); ac = sum(len(e.link_faces) == 1 for e in bm.edges); cok = sum(len(e.link_faces) > 2 for e in bm.edges); basi = sum(not v.link_faces for v in bm.verts); hac = bm.calc_volume(signed=True); bm.free()
    if not len(T): raise RuntimeError(o.name + ': yuz yok')
    if not np.isfinite(V).all(): s.append('sonsuz/NaN konum')
    A = np.array([t.area for t in me.loop_triangles]); sf = int((A < 1e-10).sum()); r = dict(ad=o.name, nokta=len(V), ucgen=len(T), boy=[round(float(x), 3) for x in np.ptp(V, axis=0)], acik_kenar=ac, malzeme=[m.name if m else None for m in me.materials], uv=[u.name for u in me.uv_layers], renk=[c.name for c in me.color_attributes])
    if sf: s.append(f'{sf} sifir alanli ucgen')
    if cok: s.append(f'{cok} kenarda 3+ yuz')
    if basi: s.append(f'{basi} basibos nokta')
    if kapali and ac: s.append(f'{ac} acik kenar')
    if kapali and hac <= 0: s.append('yuzler ters')
    if any(m is None for m in me.materials) or not me.materials: s.append('malzeme yuvasi bos')
    if uv:
        if not me.uv_layers: s.append('UV yok (FLOAT2 + CORNER degil?)')
        for u in me.uv_layers:
            U = np.empty(len(me.loops) * 2, 'f'); u.uv.foreach_get('vector', U); U = U.reshape(-1, 2)[T]; a = U[:, 1] - U[:, 0]; b = U[:, 2] - U[:, 0]; al = np.abs(a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]) / 2; dol = A > 1e-10; sif = int((al[dol] < 1e-12).sum())
            if sif: s.append(f'{u.name}: {sif} ucgenin UV alani sifir')
            y = np.sqrt(al[dol] / A[dol]); y = y[y > 0]
            if len(y): r[u.name + '_yogunluk'] = [round(float(np.percentile(y, k)), 3) for k in (5, 50, 95)]
    r['SORUN'] = s; return r
def hazirla(o, sert_kose=None):
    """Ucgenler (n-gen motorda farkli ucgenlenmesin), Col'u etkin yapar."""
    me = o.data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3]); bm.to_mesh(me); bm.free()
    if 'Col' in me.color_attributes: me.color_attributes.active_color_name = 'Col'
    for a in [a.name for a in me.attributes if not a.is_internal and a.name not in ('position', 'sharp_edge', 'sharp_face', 'material_index', 'custom_normal', 'Col') and a.name not in me.uv_layers and not a.is_required]: me.attributes.remove(me.attributes[a])
    return o
def carpisma(o, ad=None, en_cok=255):
    """Tek disbukey kabuk (Unity Convex siniri 255 ucgen)."""
    bm = bmesh.new(); bm.from_mesh(o.data); r = bmesh.ops.convex_hull(bm, input=bm.verts); bmesh.ops.delete(bm, geom=list({g for g in r['geom_interior'] + r['geom_unused'] if isinstance(g, bmesh.types.BMVert)}), context='VERTS'); bmesh.ops.triangulate(bm, faces=bm.faces); me = bpy.data.meshes.new(ad or o.name + '_COL'); bm.to_mesh(me); bm.free(); k = bpy.data.objects.new(me.name, me); k.matrix_world = o.matrix_world; bpy.context.scene.collection.objects.link(k)
    if len(me.polygons) > en_cok: d = k.modifiers.new('d', 'DECIMATE'); d.ratio = en_cok / len(me.polygons) * .97; dg = bpy.context.evaluated_depsgraph_get(); dg.update(); y = bpy.data.meshes.new_from_object(k.evaluated_get(dg)); k.modifiers.clear(); k.data = y; y.name = k.name
    return k
def seyrelt(o, ucgen, ad):
    """LOD: Decimate. Hazir ag icin; ureticide kesit sayisi dusurulebiliyorsa o daha temiz."""
    n = sum(len(p.vertices) - 2 for p in o.data.polygons); k = o.copy(); k.data = o.data.copy(); bpy.context.scene.collection.objects.link(k); d = k.modifiers.new('d', 'DECIMATE'); d.ratio = min(1., ucgen / n); dg = bpy.context.evaluated_depsgraph_get(); dg.update(); me = bpy.data.meshes.new_from_object(k.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); k.modifiers.clear(); k.data = me; k.name = me.name = ad; return k
def fbx_yaz(O, yol, hareket=False):
    """Sabit ag: eksen dosyada pisirilir (parcacik agi yan yatmaz). hareket=True: kemik ya da shape key."""
    bpy.ops.object.select_all(action='DESELECT')
    for o in O: o.hide_render = False; o.hide_set(False); o.select_set(True)
    bpy.context.view_layer.objects.active = O[0]
    bpy.ops.export_scene.fbx(filepath=os.path.abspath(yol), use_selection=True, object_types={'MESH', 'ARMATURE'} if hareket else {'MESH'}, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', bake_space_transform=not hareket, mesh_smooth_type='OFF', colors_type='LINEAR', prioritize_active_color=True, add_leaf_bones=False, bake_anim=hareket, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, bake_anim_simplify_factor=0., path_mode='STRIP'); return yol
def ozet(o):
    me = o.data; me.calc_loop_triangles(); d = dict(ucgen=len(me.loop_triangles), malzeme=len(me.materials)); A = np.array([(o.matrix_world @ v.co)[:] for v in me.vertices]); d['boy'] = np.ptp(A, axis=0).round(4).tolist()
    d['uv'] = {}
    for u in me.uv_layers: U = np.empty(len(me.loops) * 2, 'f'); u.uv.foreach_get('vector', U); d['uv'][u.name] = [round(float(x), 3) for x in (*U.reshape(-1, 2).min(0), *U.reshape(-1, 2).max(0), U.mean())]
    for c in me.color_attributes:
        n = len(c.data); C = np.empty(n * 4, 'f'); c.data.foreach_get('color', C); C = C.reshape(-1, 4)
        if c.domain == 'POINT': vi = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', vi); C = C[vi]
        d['renk'] = C.mean(0).round(3).tolist()
    return d
def geri_oku(yol, once):
    """once: {ad: ozet(o)} yazmadan alinir. FBX'i ayni surecte geri okur, farki sayar. Kaynak nesneler yeniden adlandirilmis olabilir."""
    var = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=os.path.abspath(yol), colors_type='LINEAR'); Y = [o for o in bpy.data.objects if o not in var]; s = []; bpy.context.view_layer.update()
    for ad, e in once.items():
        o = next((x for x in Y if x.type == 'MESH' and x.name.rsplit('.', 1)[0] == ad.rsplit('.', 1)[0] or x.name == ad), None)
        if o is None: s.append(ad + ' dosyada yok'); continue
        y = ozet(o)
        for k in ('ucgen', 'malzeme'):
            if e[k] != y[k]: s.append(f'{ad} {k}: {e[k]} -> {y[k]}')
        if np.abs(np.array(e['boy']) - y['boy']).max() > 2e-3: s.append(f"{ad} boy {e['boy']} -> {y['boy']}")
        if list(e['uv']) != list(y['uv']) or any(np.abs(np.array(e['uv'][q]) - y['uv'][q]).max() > 5e-3 for q in e['uv']): s.append(f"{ad} UV {e['uv']} -> {y['uv']}")
        if ('renk' in e) != ('renk' in y) or 'renk' in e and np.abs(np.array(e['renk']) - y['renk']).max() > 6e-3: s.append(f"{ad} renk {e.get('renk')} -> {y.get('renk')}")
    for o in Y: bpy.data.objects.remove(o)
    return s or ['AYNI']
# ---------- ornekleri Unity nokta listesine ----------
def ornekler(o):
    """[(kaynak adi, dunya matrisi, {ad: deger})] ; gerceklestirilmemis ornekler."""
    dg = bpy.context.evaluated_depsgraph_get(); dg.update(); gs = o.evaluated_get(dg).evaluated_geometry(); pc = gs.instances_pointcloud()
    if pc is None: return []
    ref = [r.name if r is not None else None for r in gs.instance_references()]; at = pc.attributes; ek = {a.name: a for a in at if a.data_type == 'FLOAT' and not a.name.startswith('.')}
    ix = [at['.reference_index'].data[i].value for i in range(len(pc.points))]; var = [i for i, r in enumerate(ix) if 0 <= r < len(ref) and ref[r] is not None]
    if len(var) < len(ix): print(f'UYARI {o.name}: {len(ix) - len(var)} bos ornek atlandi')
    return [(ref[ix[i]], o.matrix_world @ at['instance_transform'].data[i].value.copy(), {k: a.data[i].value for k, a in ek.items()}) for i in var]
def unity_yaz(nesneler, yol, basamak=4):
    """Blender (x,y,z) -> Unity (-x,z,-y); JsonUtility icin duz diziler. Unity'de denendi (445 ornek, en cok 0,23 mm)."""
    J = dict(turler=[], tur=[], konum=[], donus=[], olcek=[])
    for ad, m, _ in (x for o in nesneler for x in ornekler(o)):
        if ad not in J['turler']: J['turler'].append(ad)
        p, q, s = m.decompose(); assert min(s) > 0, 'eksi olcek'; J['tur'].append(J['turler'].index(ad)); J['konum'] += [-p.x, p.z, -p.y]; J['donus'] += [q.x, -q.z, q.y, q.w]; J['olcek'] += [s.x, s.z, s.y]
    for k in ('konum', 'donus', 'olcek'): J[k] = [round(x, basamak) for x in J[k]]
    json.dump(J, open(yol, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')); return J
