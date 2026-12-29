# -*- coding: utf-8 -*-
"""G8 SDF/hacim: kaynastir_agaci (ayri parcalari tek kabuk yapar, ic koseleri r yaricapiyla doldurur) ve kaya_agaci (duzlem kesisimi). Sonra oyuna(): ucgen azaltma + UV.
    o = uret(kaynastir_agaci(), 'Kemer', Parçalar=kol, Kaynak=.15); k = oyuna(o, 1500, 'SM_Kemer')
Voksel = en uzun boy / Çözünürlük. 40 ile dene, 80-120 ile bitir; her iki kat ~4 kat nokta, offset 5-7 kat sure."""
from gn import *
import bmesh
def kaynastir_agaci():
    a = Agac('GN_Kaynastir', [('Geometry', 'GEOMETRY'), 'Biçim', ('Parçalar', 'COLLECTION', None, None, None, None, 'kapalı ağlar'), ('Kaynak', 'FLOAT', .15, 0, 10, 'DISTANCE', 'iç köşe yarıçapı; 0: sert birleşim'), ('Dış köşe', 'FLOAT', .04, 0, 10, 'DISTANCE', 'dış köşe yarıçapı; köşe tırtığını da siler'), ('Şişir', 'FLOAT', 0., -2, 2, 'DISTANCE'), ('Pürüz', 'FLOAT', 0., 0, 1, 'DISTANCE'), ('Pürüz boyu', 'FLOAT', .4, .01, 50, 'DISTANCE'), 'Ağ', ('Çözünürlük', 'INT', 50, 8, 160), ('Yumuşatma', 'INT', 4, 0, 50), ('Doku boyu', 'FLOAT', 1., .01, 100, 'DISTANCE'), ('Malzeme', 'MATERIAL')])
    with a.bolum('Parçalar ve voksel'):
        g = a.gercek(a.birlestir(a['Geometry'], a.koleksiyon(a['Parçalar'], False))); k = a.n('BoundBox', {'Geometry': g}); d = k['Max'] - k['Min']; v = a.en_cok(a.en_cok(d.x, d.y, d.z) / a['Çözünürlük'], .0005)
    with a.bolum('SDF: birleş, +r, -r'):
        s = a.n('MeshToSDFGrid', {'Mesh': g, 'Voxel Size': v, 'Band Width': 3}); r = a.en_az(a['Kaynak'], v * 14.); t = a.n('SDFGridOffset', {0: a.n('SDFGridOffset', {0: s, 'Distance': r}), 'Distance': -r}); s = a.sec(r > v * .25, t, s, 'FLOAT'); s0 = s; q = a.en_az(a['Dış köşe'], v * 14.); s = a.sec(q > v * .25, a.n('SDFGridOffset', {0: a.n('SDFGridOffset', {0: s, 'Distance': -q}), 'Distance': q}), s, 'FLOAT'); s = a.sec(abs(a['Şişir']) > v * .1, a.n('SDFGridOffset', {0: s, 'Distance': a['Şişir']}), s, 'FLOAT')
    with a.bolum('Ağ'):
        m = a.n('GridToMesh', {'Grid': s, 'Threshold': 0., 'Adaptivity': 0.}); yok = a.n('AttributeDomainSize', {'Geometry': m})['Face Count'] < 1; m = a.sec(yok, a.uyari(yok, 'Dış köşe ya da Şişir biçimi yok etti; onlarsız gösteriliyor', a.n('GridToMesh', {'Grid': s0, 'Threshold': 0., 'Adaptivity': 0.})), m, 'GEOMETRY'); m = a.n('SetPosition', {'Geometry': m, 'Position': a.n('BlurAttribute', {'Value': a.konum, 'Iterations': a['Yumuşatma']}, data_type='FLOAT_VECTOR')}); m = a.n('SetPosition', {'Geometry': m, 'Offset': a.normal * (a.gurultu(a.konum, 1. / a['Pürüz boyu'], 4.) * a['Pürüz'])})
    with a.bolum('Çıkış'): m = a.malzeme(a.yumusak(a.kutu_uv(m, a['Doku boyu'])), a['Malzeme'])
    return a.bitir(m)
def kaya_agaci():
    """Her duzlem bir kesim: Repeat Zone icinde ALAN biriktirilir (geometri degil), sonda Volume Cube'e yazilir."""
    a = Agac('GN_Kaya', ['Biçim', ('Tohum', 'INT', 1, 0, 9999), ('Boy', 'VECTOR', (1.2, .9, .75)), ('Kesim', 'INT', 15, 4, 60), ('Kenar yumuşaklığı', 'FLOAT', .03, .001, 1), ('Pürüz', 'FLOAT', .03, 0, 1), ('Pürüz boyu', 'FLOAT', .4, .01, 10, 'DISTANCE'), 'Ağ', ('Çözünürlük', 'INT', 72, 8, 128), ('Yumuşatma', 'INT', 3, 0, 20, None, 'voksel tırtığını siler'), ('Doku boyu', 'FLOAT', 1., .01, 100, 'DISTANCE'), ('Malzeme', 'MATERIAL')])
    with a.bolum('Düzlem kesimleri'):
        B = a.v('MAXIMUM', abs(a['Boy']), (.02, .02, .02)); q = a.konum / B; n = a['Kesim']; z = a.tekrar(n, d=('FLOAT', -9.)); i = z['Iteration']; T = a['Tohum'] * 131 + i; R = lambda lo, hi, s: a.rast(lo, hi, s, T)
        h = 1. - (i + .5) * 2. / n; f = i * 2.39996 + R(-.5, .5, 1); y = a.m('SQRT', a.en_cok(1. - h * h, 0.)); N = a.xyz(y * a.m('COSINE', f), y * a.m('SINE', f), h + R(-.2, .2, 2)).birim; son = i >= n - 1
        N = a.sec(son, (0., 0., -1.), N); u = a.sec(son, .55, R(.68, .98, 3)); d = z.bitir(d=a.m('SMOOTH_MAX', z['d'], q.nokta(N) - u, a['Kenar yumuşaklığı']))['d']
    with a.bolum('Hacim ve ağ'):
        en = a.en_az(B.x, B.y, B.z); d = d * en + a.gurultu(a.konum, 1. / a['Pürüz boyu'], 3., w=a['Tohum'] * 1.7) * a['Pürüz'] * en; K = B * 1.45; v = a.en_cok(K.x, K.y, K.z) * 2. / a['Çözünürlük']; C = lambda x: a.en_cok(a.m('ROUND', x * 2. / v), 4.)
        m = a.n('VolumeToMesh', {'Volume': a.n('VolumeCube', {'Density': d * -1., 'Background': -1., 'Min': K * -1., 'Max': K, 'Resolution X': C(K.x), 'Resolution Y': C(K.y), 'Resolution Z': C(K.z)}), 'Threshold': 0.}); m = a.n('SetPosition', {'Geometry': m, 'Position': a.n('BlurAttribute', {'Value': a.konum, 'Iterations': a['Yumuşatma']}, data_type='FLOAT_VECTOR')})
    with a.bolum('Çıkış'): m = a.n('Transform', {'Geometry': m, 'Translation': a.xyz(0, 0, B.z * .5)}); m = a.malzeme(a.yumusak(a.kutu_uv(m, a['Doku boyu'])), a['Malzeme'])
    return a.bitir(m)
def oyuna(ob, ucgen_, ad, aci=28, ac=True):
    """pisir -> Decimate -> temizle -> (ac) Smart UV. ac=False: agactaki kutu UV kalir, doseyen doku icin. Yuksek agi bake icin sakla."""
    o = pisir(ob, ad, bagla=True); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = min(1., ucgen_ / ucgen(o.data)); me = bpy.data.meshes.new_from_object(o.evaluated_get(_dg()), preserve_all_data_layers=True, depsgraph=_dg()); o.modifiers.clear(); o.data = me; me.name = ad
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.dissolve_degenerate(bm, dist=1e-5, edges=bm.edges)
    kal = set(bm.faces); P = []                                                             # kopuk kirintilari at: en buyuk parcanin %2'sinden kucuk
    while kal:
        y = [kal.pop()]; s = set(y)
        while y:
            for e in y.pop().edges:
                for f in e.link_faces:
                    if f in kal: kal.discard(f); s.add(f); y.append(f)
        P.append(s)
    mx = max(map(len, P)); at = [f for s in P if len(s) < mx * .02 for f in s]; bmesh.ops.delete(bm, geom=at, context='FACES') if at else 0; bm.to_mesh(me); bm.free()
    if ac:
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.01); bpy.ops.object.mode_set(mode='OBJECT')
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(aci)); o['parca'] = len(P) - len([1 for s in P if len(s) < mx * .02]); return o
from gn import _dg
