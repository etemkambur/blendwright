# -*- coding: utf-8 -*-
"""Zemine dagitim (B4 taslagi, 5.3.1'de calistirildi). Ornek (instance) kalir; Unity'ye mesh bir kez, yerler CSV olarak gider.

    maske_yaz(zemin, lambda x, y, z, egim: 0..1); s = sac(zemin, koleksiyon('Cim', L0, M, ince=True), 'sac_cim', aralik=.35); noktalari_yaz([s], 'noktalar.csv')
Maske noktada durur: zemin bolunmus olmali (sahne.zemin(12, bolum=72)). Calisan ornek: ornek_sahne.py."""
import bpy, math
from mathutils import Vector
def maske_yaz(zemin, f, ad='dagitim'):
    me = zemin.data; a = me.attributes.get(ad) or me.attributes.new(ad, 'FLOAT', 'POINT'); a.data.foreach_set('value', [min(1., max(0., float(f(*v.co, v.normal.z)))) for v in me.vertices])
def koleksiyon(ad, aglar, M, ince=False):
    """Sacilacak turun cesitleri (Ag listesi, genelde LOD0'lar) -> sahneye baglanmayan koleksiyon.
    CSV'deki tur: listede ad + A, B, C (tek cesitte ad). Sozlukte {FBX adi: Ag} anahtarin kendisi.
    CSV type: list -> ad + A, B, C (ad alone if one); dict {FBX name: Ag} -> the key itself."""
    k = bpy.data.collections.new(ad)
    C = aglar.items() if isinstance(aglar, dict) else [(ad if len(aglar) == 1 else ad + chr(65 + i), a) for i, a in enumerate(aglar)]
    for n, a in C: k.objects.link(a.nesne('%s_LOD0' % n, M, bagla=False, ince=ince))
    return k
def _golge(kol):
    """ince=True turler golge dusurmez; golgeyi kamerada gorunmeyen, gunesten uzaga kaymis kopya koleksiyon dusurur."""
    k = bpy.data.collections.new(kol.name + '_golge')
    for o in kol.objects: q = o.copy(); q.name = o.name + '_golge'; q.visible_shadow = True; q.visible_camera = False; k.objects.link(q)
    return k
def sac(zemin, kol, ad, aralik=1., maske='dagitim', olcek=(.8, 1.2), tohum=0, gom=.02, _kay=(0, 0, 0)):
    if not _kay[0] and any(not o.visible_shadow for o in kol.objects): import bitki; sac(zemin, _golge(kol), ad + '_golge', aralik, maske, olcek, tohum, gom, tuple(bitki.GUNES * -.035))
    ng = bpy.data.node_groups.new(ad, 'GeometryNodeTree'); [ng.interface.new_socket('Geometry', in_out=x, socket_type='NodeSocketGeometry') for x in ('INPUT', 'OUTPUT')]; N, L = ng.nodes.new, ng.links.new; gi, go = N('NodeGroupInput'), N('NodeGroupOutput')
    d = N('GeometryNodeDistributePointsOnFaces'); d.distribute_method = 'POISSON'; d.inputs['Distance Min'].default_value = aralik; d.inputs['Density Max'].default_value = 3. / aralik ** 2; d.inputs['Seed'].default_value = tohum
    m = N('GeometryNodeInputNamedAttribute'); m.data_type = 'FLOAT'; m.inputs['Name'].default_value = maske; c = N('GeometryNodeCollectionInfo'); c.inputs['Collection'].default_value = kol; c.inputs['Separate Children'].default_value = True; c.inputs['Reset Children'].default_value = True
    r = N('FunctionNodeRandomValue'); r.data_type = 'FLOAT_VECTOR'; r.inputs['Min'].default_value = (-.08, -.08, 0); r.inputs['Max'].default_value = (.08, .08, math.tau); r.inputs['Seed'].default_value = tohum + 1; e = N('FunctionNodeEulerToRotation'); s = N('FunctionNodeRandomValue'); s.data_type = 'FLOAT'; s.inputs['Min'].default_value, s.inputs['Max'].default_value = olcek; s.inputs['Seed'].default_value = tohum + 2
    p = N('GeometryNodeSetPosition'); p.inputs['Offset'].default_value = Vector(_kay) + Vector((0, 0, -gom)); i = N('GeometryNodeInstanceOnPoints'); i.inputs['Pick Instance'].default_value = True; al = lambda n, t='FLOAT': next(o for o in n.outputs if o.enabled)
    L(gi.outputs[0], d.inputs['Mesh']); L(al(m), d.inputs['Density Factor']); L(d.outputs['Points'], p.inputs['Geometry']); L(p.outputs[0], i.inputs['Points']); L(c.outputs[0], i.inputs['Instance']); L(al(r), e.inputs[0]); L(e.outputs[0], i.inputs['Rotation']); L(al(s), i.inputs['Scale']); L(i.outputs[0], go.inputs[0])
    o = bpy.data.objects.new(ad, zemin.data); o.matrix_world = zemin.matrix_world; bpy.context.scene.collection.objects.link(o); q = o.modifiers.new(ad, 'NODES'); q.node_group = ng; return o
def noktalari_yaz(saclar, yol):
    """saclar: sac() sonucu ya da listesi. CSV: tur,x,y,z,qx,qy,qz,qw,olcek (Unity ekseni)."""
    if isinstance(saclar, bpy.types.Object): saclar = [saclar]
    dg = bpy.context.evaluated_depsgraph_get(); S = []; ad = {o.name for o in saclar}
    for o in dg.object_instances:
        if not (o.is_instance and o.parent and o.parent.original.name in ad): continue
        p, q, s = o.matrix_world.decompose(); S.append((o.instance_object.original.name.replace('_LOD0', ''), -p.x, p.z, -p.y, q.x, -q.z, q.y, q.w, s.x))
    if not S: raise ValueError('hic ornek yok: sac() sonucunu ver (zemini degil), maske bos olmasin')
    open(yol, 'w', encoding='utf-8').write('\n'.join(t[0] + ',' + ','.join('%.5f' % x for x in t[1:]) for t in S) + '\n'); return S
