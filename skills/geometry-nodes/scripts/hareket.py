# -*- coding: utf-8 -*-
"""G5 Hareket: bayrak_agaci = formulle, dikissiz dongu (simulasyon yok, VAT'a uygun). yayilma_agaci = Simulation Zone: buz/curume bir noktadan komsuya yayilir, kristal cikar.
Simulasyonda kareleri 1'den SIRAYLA ilerlet (ilerlet()); .blend'e kaydetmeden once pisir_sim(ob)."""
from gn import *
def bayrak_agaci():
    a = Agac('GN_Bayrak', ['Ölçü', ('En', 'FLOAT', 1.8, .1, 50, 'DISTANCE'), ('Boy', 'FLOAT', 1.1, .1, 50, 'DISTANCE'), ('En dilim', 'INT', 24, 2, 200), ('Boy dilim', 'INT', 12, 2, 200), 'Rüzgâr', ('Genlik', 'FLOAT', .16, 0, 5, 'DISTANCE'), ('Dalga', 'FLOAT', 1.4, .1, 10, None, 'bez boyunca dalga sayısı'), ('Karışıklık', 'FLOAT', .5, 0, 3), ('Sarkma', 'FLOAT', .12, 0, 5, 'DISTANCE'), 'Döngü', ('Kare', 'INT', 48, 2, 1000, None, 'klip 1..Kare; Kare+1 = 1'), ('Tur', 'INT', 2, 1, 20, None, 'döngüde kaç dalga geçer; tam sayı'), ('Tohum', 'FLOAT', 0.), ('Malzeme', 'MATERIAL')])
    with a.bolum('Döngü zamanı'): f = a.m('FRACT', (a.zaman['Frame'] - 1.) / a['Kare']) * math.tau
    with a.bolum('Bez ağı'): g = a.n('MeshGrid', {'Size X': 1., 'Size Y': 1., 'Vertices X': a['En dilim'] + 1, 'Vertices Y': a['Boy dilim'] + 1}); s = a.n('SeparateXYZ', {0: g['UV Map']}); g, c = a.yakala(g['Mesh'], 'POINT', U=('FLOAT', s['X']), V=('FLOAT', s['Y'])); g = a.uv(g, a.xyz(s['X'], s['Y']))
    with a.bolum('Dalga'):
        u, v = c.U, c.V; F = u * a['Dalga'] * math.tau - f * a['Tur']; R = .45; n = a.gurultu(a.xyz(u * 2.2 + a.m('COSINE', f) * R, v * 1.6, a['Tohum']), 1., 1., w=a.m('SINE', f) * R + a['Tohum']) * a['Karışıklık']
        zarf = a.m('POWER', u, .75); y = (a.m('SINE', F + v * .9) + n * 1.6) * zarf * a['Genlik']; x = u * a['En'] - zarf * u * a['Genlik'] * a['Genlik'] * a['Dalga'] * a['Dalga'] * 2.2 / a['En'] * (1. - a.m('COSINE', F * 2.) * .15)      # dalgalanan bez kisalir
        z = v * a['Boy'] - a['Sarkma'] * u * u * (1. + n * .5); g = a.n('SetPosition', {'Geometry': g, 'Position': a.xyz(a.en_cok(x, u * a['En'] * .3), y, z)})
    with a.bolum('Çıkış'): g = a.malzeme(a.yumusak(g), a['Malzeme'])
    return a.bitir(g)
def yayilma_agaci():
    a = Agac('GN_Yayilma', [('Geometry', 'GEOMETRY'), 'Yayılma', ('Kaynak', 'OBJECT', None, None, None, None, 'boş nesne: başlangıç yeri'), ('Başlangıç', 'FLOAT', .3, .01, 50, 'DISTANCE'), ('Hız', 'FLOAT', 6., 0, 60, None, 'bir noktanın dolma hızı (1/sn)'), ('Düzensizlik', 'FLOAT', .3, 0, .9), 'Kristal', ('Oran', 'FLOAT', .22, 0, 1, 'FACTOR'), ('Kristal boyu', 'FLOAT', .5, 0, 10, 'DISTANCE'), ('Tohum', 'INT', 0), ('Yüzey malzemesi', 'MATERIAL'), ('Kristal malzemesi', 'MATERIAL')])
    with a.bolum('Başlangıç'): d = (a.konum - a.nesne(a['Kaynak'])['Location']).boy; g = a.yaz(a['Geometry'], 'isi', a.sec(d < a['Başlangıç'], 1., 0.))
    with a.bolum('Simülasyon: komşu ortalaması eşiği geçince dolar'):
        z = a.simulasyon(Geometry=g); i = a.oku('isi'); b = a.n('BlurAttribute', {'Value': i, 'Iterations': 1}, data_type='FLOAT'); e = a.aralik(a.gurultu(a.konum, 2.8, 3.), -.3, .3, .03, .05 + a['Düzensizlik']); y = a.en_az(i + a.sec((b > e) | (i > 0.), z['Delta Time'] * a['Hız'], 0.), 1.); r = z.bitir(Geometry=a.yaz(z['Geometry'], 'isi', y))['Geometry']
    with a.bolum('Kristal: sayısı sabit, boyu ısı kadar'):
        i = a.oku('isi'); t = a['Tohum']; k = a.n('MeshCone', {'Vertices': 5, 'Radius Top': .03, 'Radius Bottom': .16, 'Depth': 1.})['Mesh']; k = a.n('Transform', {'Geometry': k, 'Translation': (0, 0, .42)}); k = a.kutu_uv(k); N = (a.normal + a.rast((-.5, -.5, 0), (.5, .5, 0), t + 1, tip='FLOAT_VECTOR')).birim
        o = a.ornekle(r, k, Selection=a.rast(0., 1., t) < a['Oran'], Rotation=a.n('AlignRotationToVector', {'Vector': N}, axis='Z'), Scale=a.xyz(1, 1, 1) * a.en_cok(yum3(a, i), .0001) * a.rast(.35, 1., t + 2) * a['Kristal boyu'])
        o = a.malzeme(a.renk(a.gercek(o), 1.), a['Kristal malzemesi'])
    with a.bolum('Çıkış'): r = a.malzeme(a.renk(r, i), a['Yüzey malzemesi']); g = a.n('RemoveAttribute', {'Geometry': a.birlestir(r, o), 'Name': 'isi'})
    return a.bitir(g)
def yum3(a, x): return a.aralik(x, .3, 1., tip='SMOOTHSTEP')
def ilerlet(son, is_=None, bas=1):
    sc = bpy.context.scene; sc.frame_start = bas; sc.frame_end = max(son, sc.frame_end)
    for f in range(bas, son + 1): sc.frame_set(f); is_(f) if is_ else bpy.context.evaluated_depsgraph_get()
def pisir_sim(ob, son):
    """Simulasyonu .blend icine pisirir: sonra kareler karisik gezilebilir."""
    sc = bpy.context.scene; sc.frame_start, sc.frame_end = 1, son; bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active = ob; bpy.ops.object.simulation_nodes_cache_bake(selected=True)
