# -*- coding: utf-8 -*-
"""G10 Yikim. kir_agaci: agacta Voronoi kirma (canli ayar, Patlat kaydiricisi). parcala: sonucu parca nesnelerine boler, pivot kutle merkezi. dusur: rigid body kaydi. kemige: tek ag + parca basina kemik, FBX animasyonu.
Girdi KAPALI ag olmali, olcegi uygulanmis. Parca² boolean yapar: 30 parca ~0,2 sn, 80 parca ~1 sn."""
from gn import *
import bmesh, numpy as np
from mathutils import Matrix
def kir_agaci():
    a = Agac('GN_Kir', [('Geometry', 'GEOMETRY'), 'Kırma', ('Parça', 'INT', 24, 1, 80), ('Tohum', 'INT', 1, 0, 9999), ('Vuruş', 'OBJECT', None, None, None, None, 'boş nesne: çevresinde küçük parça'), ('Yoğunlaşma', 'FLOAT', .6, 0, 1, 'FACTOR', 'Vuruş yakınına toplanan parça oranı'), ('Boşluk', 'FLOAT', 0., 0, 1, 'DISTANCE'), 'Önizleme', ('Patlat', 'FLOAT', 0., 0, 10, None, 'dışa verirken 0'), 'Malzeme-', ('İç malzeme', 'MATERIAL'), ('Doku boyu', 'FLOAT', 1., .01, 100, 'DISTANCE')])
    with a.bolum('Tohum noktaları: ağın içinde'):
        G = a['Geometry']; k = a.n('BoundBox', {'Geometry': G}); p = a.rast((0, 0, 0), (1, 1, 1), a['Tohum'], tip='FLOAT_VECTOR'); p = k['Min'] + (k['Max'] - k['Min']) * p; V = a.n('ObjectInfo', {'Object': a['Vuruş']}, transform_space='RELATIVE'); var = V['Location'].boy + V['Scale'].boy > .001
        ya = (a.rast(0., 1., a['Tohum'] + 1) < a['Yoğunlaşma']) & var; p = a.sec(ya, a.kar(a.m('SQRT', a.rast(0., .55, a['Tohum'] + 2)), V['Location'], p), p); n = a.n('Points', {'Count': a['Parça'] * 12, 'Position': p})
        r = a.n('Raycast', {'Target Geometry': G, 'Ray Direction': (.0123, .0271, 1.), 'Ray Length': 1e5, 'Attribute': a.n('InputNormal')['True Normal']}, data_type='FLOAT_VECTOR'); ic = r['Is Hit'] & (r['Attribute'].nokta((.0123, .0271, 1.)) > 0.); n = a.n('DeleteGeometry', {'Geometry': n, 'Selection': ~ic}, domain='POINT'); n = a.n('DeleteGeometry', {'Geometry': n, 'Selection': a.sira >= a['Parça']}, domain='POINT')
    with a.bolum('Kesici küp: üst yüzü z=0'):
        b = (k['Max'] - k['Min']).boy * 2.1; c = a.n('SetPosition', {'Geometry': a.n('MeshCube', {'Size': a.xyz(b, b, b)})['Mesh'], 'Offset': a.xyz(0, 0, b * -.5)}); c = a.yaz(c, 'ic', 1., alan='FACE'); c = a.malzeme(a.uv(c, a.konum / a['Doku boyu']), a['İç malzeme']); g0 = a.yaz(a.yaz(G, 'ic', 0., alan='FACE'), 'n0', a.n('FieldOnDomain', {'Value': a.normal}, data_type='FLOAT_VECTOR', domain='CORNER'), 'FLOAT_VECTOR', 'CORNER')      # n0: kirilmamis kose normali; boolean UV gibi tasir (noktadan ornekleme duz yuzde golge lekesi yapiyordu)
    with a.bolum('Her nokta için: bütün komşularla kes'):
        fi = a.n('ForeachGeometryElementInput'); fo = a.n('ForeachGeometryElementOutput'); fi.d.pair_with_output(fo.d); fo.d.domain = 'POINT'; a.ver(fi, 'Geometry', n); say = a.n('AttributeDomainSize', {'Geometry': n}, component='POINTCLOUD')['Point Count']
        # A ve i bolgeye GIRDI olarak verilir: boylece tekrar bolgesi foreach'in icine yuvalanir, yoksa bag gecersiz
        al = lambda i: a.n('SampleIndex', {'Geometry': n, 'Value': a.konum, 'Index': i}, data_type='FLOAT_VECTOR'); A0 = al(fi['Index']); z = a.tekrar(say, Geometry=g0, A=('VECTOR', A0), i=('INT', fi['Index'])); A = z['A']; B = al(z['Iteration']); y = (A - B).birim
        R = a.n('AlignRotationToVector', {'Vector': y}, axis='Z'); ks = a.n('SetPosition', {'Geometry': c, 'Position': a.n('RotateVector', {'Vector': a.konum, 'Rotation': R}), 'Offset': (A + B) * .5 + y * (a['Boşluk'] * .5)}); bo = a.n('MeshBoolean', {'Mesh 1': z['Geometry'], 'Mesh 2': ks}, operation='DIFFERENCE', solver='MANIFOLD')
        h = z.bitir(Geometry=a.sec(z['i'].esit(z['Iteration']), z['Geometry'], bo['Mesh']), A=A, i=z['i'])['Geometry']; h = a.yaz(h, 'parca', fi['Index'], 'INT', 'FACE')
        dn = a.oku('n0', 'FLOAT_VECTOR'); icm = a.n('FieldOnDomain', {'Value': a.oku('ic')}, data_type='FLOAT', domain='FACE') > .5; h = a.n('SetMeshNormal', {'Mesh': h, 'Custom Normal': a.sec(icm, a.n('FieldOnDomain', {'Value': a.n('InputNormal')['True Normal']}, data_type='FLOAT_VECTOR', domain='FACE'), dn)}, mode='FREE', domain='CORNER')      # dis yuzde kirilmamis agin normali: catlak izi gorunmez
        h = a.n('SetPosition', {'Geometry': h, 'Offset': (A0 - (k['Min'] + k['Max']) * .5) * a['Patlat']}); a.ver(fo, 'Generation_0', a.n('RemoveAttribute', {'Geometry': h, 'Name': 'n0'}))
    with a.bolum('Çıkış'): g = a.malzeme(fo['Generation_0'], a['İç malzeme'], icm)                                                                  # boolean kesicinin malzemesini bazen dusurur: sonda yeniden
    return a.bitir(g)
def parcala(ob, ad='Parca'):
    """pisir -> 'parca' + ada -> nesneler; pivot kutle merkezi, o['hacim'] m3. Normal korunur."""
    o = pisir(ob, ad + '_hep', bagla=False); me = o.data; F = np.empty(len(me.polygons), 'i'); me.attributes['parca'].data.foreach_get('value', F); CN = np.array([n.vector[:] for n in me.corner_normals]); at = me.attributes.new('n0', 'FLOAT_VECTOR', 'CORNER'); at.data.foreach_set('vector', CN.astype('f').ravel()); out = []; bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); kal = set(range(len(bm.faces))); G = []
    while kal:
        i = kal.pop(); y = [i]; s = [i]
        while y:
            for e in bm.faces[y.pop()].edges:
                for f in e.link_faces:
                    if f.index in kal and F[f.index] == F[i]: kal.discard(f.index); y.append(f.index); s.append(f.index)
        G.append((F[i], s))
    for j, (p, s) in enumerate(sorted(G)):
        b = bm.copy(); s = set(s); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[f for f in b.faces if f.index not in s], context='FACES'); V = 0; C = Vector()
        for t in b.calc_loop_triangles(): A, B, D = [l.vert.co for l in t]; v = A.dot(B.cross(D)) / 6; V += v; C += v * (A + B + D) / 4
        if V < 1e-9: b.free(); continue
        C /= V; [setattr(v, 'co', v.co - C) for v in b.verts]; q = bpy.data.meshes.new(f'{ad}_{j:02d}'); b.to_mesh(q); b.free(); [q.materials.append(m) for m in me.materials]; N = [x.vector[:] for x in q.attributes['n0'].data]
        for x in ('n0', 'parca', 'ic'): q.attributes.remove(q.attributes[x]) if x in q.attributes else 0
        q.normals_split_custom_set(N); k = bpy.data.objects.new(q.name, q); k.matrix_world = ob.matrix_world @ Matrix.Translation(C); k['hacim'] = V; bpy.context.scene.collection.objects.link(k); out.append(k)
    bm.free(); bpy.context.view_layer.update(); return out
def dusur(P, kare, zemin=None, sabit=(), yogunluk=2400., it=None):
    """Rigid body: CONVEX_HULL, pay kapali (acik pay bitisik parcalari patlatir). Donen: (kare, parca, 4, 4) dunya matrisleri. it(P): ilk hiz icin anahtar vb."""
    sc = bpy.context.scene; bpy.ops.rigidbody.world_add() if not sc.rigidbody_world else 0; w = sc.rigidbody_world; w.collection = w.collection or bpy.data.collections.new('RB'); w.point_cache.frame_start = 1; w.point_cache.frame_end = kare; w.substeps_per_frame = 20; sc.frame_start, sc.frame_end = 1, kare; sc.frame_set(1)
    for o in list(P) + ([zemin] if zemin else []):
        if o.name not in w.collection.objects: w.collection.objects.link(o)
        r = o.rigid_body; r.type = 'PASSIVE' if o is zemin or o in sabit else 'ACTIVE'; r.collision_shape = 'MESH' if o is zemin else 'CONVEX_HULL'; r.use_margin = False if o is not zemin else r.use_margin; r.friction = .7; r.restitution = .05
        if o is not zemin: r.mass = max(.01, o['hacim'] * yogunluk)
    if it: it(P)
    M = np.zeros((kare, len(P), 4, 4))
    for f in range(1, kare + 1):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); M[f - 1] = [np.array(o.evaluated_get(dg).matrix_world) for o in P]
    return M
def kemige(P, M, ad='Enkaz'):
    """Parcalar -> tek ag, parca basina kemik, anahtarli hareket. Unity: Generic."""
    sc = bpy.context.scene; ar = bpy.data.armatures.new(ad + '_Iskelet'); ao = bpy.data.objects.new(ad + '_Iskelet', ar); sc.collection.objects.link(ao); bm = bmesh.new(); N = []; W = []; mats = P[0].data.materials[:]
    for i, o in enumerate(P):
        n0 = len(bm.verts); q = o.data.copy(); R = Matrix(M[0, i]); D = R.to_3x3(); N += [(D @ x.vector).normalized()[:] for x in o.data.corner_normals]; q.transform(R); bm.from_mesh(q); bpy.data.meshes.remove(q); W.append((n0, len(bm.verts)))
    me = bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); [me.materials.append(m) for m in mats]; me.normals_split_custom_set(N); go = bpy.data.objects.new(ad, me); sc.collection.objects.link(go); go.parent = ao; go.modifiers.new('A', 'ARMATURE').object = ao
    bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = ao; ao.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); kok = ar.edit_bones.new('Kok'); kok.head = (0, 0, 0); kok.tail = (0, 0, .2)
    for i in range(len(P)): b = ar.edit_bones.new(f'p{i:03d}'); b.head = M[0, i, :3, 3]; b.tail = b.head + Vector((0, 0, .1)); b.parent = kok
    bpy.ops.object.mode_set(mode='OBJECT')
    for i, (x, y) in enumerate(W): go.vertex_groups.new(name=f'p{i:03d}').add(range(x, y), 1., 'REPLACE')
    on = {}
    for f in range(len(M)):
        for i in range(len(P)):
            pb = ao.pose.bones[f'p{i:03d}']; B = pb.bone.matrix_local; l, q, _ = (B.inverted() @ Matrix(M[f, i]) @ Matrix(M[0, i]).inverted() @ B).decompose()
            if i in on and q.dot(on[i]) < 0: q.negate()
            on[i] = q.copy(); pb.rotation_mode = 'QUATERNION'; pb.location = l; pb.rotation_quaternion = q; pb.keyframe_insert('location', frame=f + 1); pb.keyframe_insert('rotation_quaternion', frame=f + 1)
    return ao, go
