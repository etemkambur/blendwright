# -*- coding: utf-8 -*-
"""G2 Dagitim: kurallara gore, cakismadan. Uc katman (buyukten kucuge) tek agacta; her katman oncekilerin yerini bilir.
    t = dagit_agaci(); o = uret(t, 'Dagitim', zemin_mesh, Büyük=kol1, Orta=kol2, Küçük=kol3, Yol=yol_egrisi, Yasak=kol)
Kaynak nesneler: gercek boyda, orijin dipte, koleksiyonda. 'Gerçek' kapaliyken ornek kalir -> disari.unity_yaz; acikken tek ag."""
from gn import *
def katman_agaci():
    a = Agac('GN_Katman', [('Zemin', 'GEOMETRY'), ('Öncekiler', 'GEOMETRY'), ('Engel', 'GEOMETRY'), ('Yasak', 'GEOMETRY'), ('Kaynak', 'COLLECTION'), ('Yol payı', 'FLOAT', 1., 0, 100), ('Yarıçap', 'FLOAT', 1., .05, 100), ('Sıklık', 'FLOAT', 1., 0, 1), ('Eğim', 'FLOAT', .6, 0, 1.6), ('Yükseklik alt', 'FLOAT', -1000.), ('Yükseklik üst', 'FLOAT', 1000.), ('Ölçek alt', 'FLOAT', .8, .05, 10), ('Ölçek üst', 'FLOAT', 1.2, .05, 10), ('Normale uy', 'FLOAT', 0., 0, 1), ('Gömme', 'FLOAT', .05), ('Öbek', 'FLOAT', 0., 0, 1), ('Tohum', 'INT', 0)], [('Noktalar', 'GEOMETRY')], arac=True)
    with a.bolum('Aday noktalar'):
        r = a['Yarıçap'] * a.en_cok(a['Ölçek üst'], a['Ölçek alt']); d0 = r * 2.
        alan = a.n('AttributeStatistic', {'Geometry': a['Zemin'], 'Attribute': a.n('InputMeshFaceArea')}, data_type='FLOAT', domain='FACE')['Sum']
        d = a.en_cok(d0, a.m('SQRT', alan * (.6 / 60000.)))                                                    # en cok ~60 bin nokta: yanlis birim Blender'i dondurmasin
        n = a.n('DistributePointsOnFaces', {'Mesh': a['Zemin'], 'Distance Min': d, 'Density Max': 6. / (d * d), 'Seed': a['Tohum']}, distribute_method='POISSON')
    with a.bolum('Yumuşak kurallar (0-1)'):
        p = a.konum; aci = a.m('ARCCOSINE', a.en_az(n['Normal'].nokta(YON), 1.)); s = a.aralik(aci, a['Eğim'] - .12, a['Eğim'], 1., 0.)
        z = a.n('SeparateXYZ', {0: a.konum})['Z']; s = s * (z >= a['Yükseklik alt']) * (z <= a['Yükseklik üst'])
        ob = a.aralik(a.gurultu(p, .16, 1., w=a['Tohum'] * 7.31), -.05, .12); s = s * a.kar(a['Öbek'], 1., ob) * a['Sıklık']
        kay = a.koleksiyon(a['Kaynak']); bos = a.n('AttributeDomainSize', {'Geometry': kay}, component='INSTANCES')['Instance Count'] < 1     # kaynaksiz katman alttakilerin yerini kapatmasin
        at1 = (a.rast(0., 1., a['Tohum'] + 11) >= s) | bos
    with a.bolum('Kesin yasaklar'):
        p = a.konum; e = a.n('Proximity', {'Geometry': a['Engel']}, target_element='EDGES'); at = at1 | (e['Is Valid'] & (e['Distance'] < a['Yol payı'] + a['Yarıçap'] * .5))
        y = a.n('Proximity', {'Geometry': a['Yasak']}, target_element='FACES'); at = at | (y['Is Valid'] & (y['Distance'] < a['Yarıçap']))
        at = at | a.n('Raycast', {'Target Geometry': a['Yasak'], 'Source Position': p, 'Ray Direction': YON, 'Ray Length': 1000.})['Is Hit']      # binanin ici
    with a.bolum('Önceki katmanla çakışma'):
        for g in ('Büyük', 'Orta'):                                                                              # katman basina en buyuk yaricap: guvenli taraf
            G = a.n('SeparateGeometry', {'Geometry': a['Öncekiler'], 'Selection': a.oku('kat', 'INT').esit(0 if g == 'Büyük' else 1)}, domain='POINT')['Selection']
            q = a.n('Proximity', {'Geometry': G}, target_element='POINTS'); rm = a.n('AttributeStatistic', {'Geometry': G, 'Attribute': a.oku('r')}, data_type='FLOAT', domain='POINT')['Max']
            at = at | (q['Is Valid'] & (q['Distance'] < rm + a['Yarıçap'] * a['Ölçek üst']))
    with a.bolum('Yön, ölçek, örnek'):
        N = a.n('CaptureAttribute', {'Geometry': n['Points']}, domain='POINT'); N.d.capture_items.new('VECTOR', 'N'); N.d.capture_items.new('BOOLEAN', 'at'); a.ver(N, 'N', n['Normal']); a.ver(N, 'at', at)
        nk = a.n('DeleteGeometry', {'Geometry': N['Geometry'], 'Selection': N['at']}, domain='POINT')
        ol = a.rast(a['Ölçek alt'], a['Ölçek üst'], a['Tohum'] + 12); nk, c = a.yakala(nk, 'POINT', S=('FLOAT', ol))
        nk = a.yaz(nk, 'r', c.S * a['Yarıçap'])
        yn = a.kar(a['Normale uy'], YON, N['N']); r = a.n('AlignRotationToVector', {'Vector': yn}, axis='Z'); r = a.n('RotateRotation', {'Rotation': r, 'Rotate By': a.n('AxisAngleToRotation', {'Axis': YON, 'Angle': a.rast(0., math.tau, a['Tohum'] + 13)})}, rotation_space='LOCAL')
        o = a.ornekle(nk, kay, Pick_Instance=True, Instance_Index=a.rast(0, 9999, a['Tohum'] + 14, tip='INT'), Rotation=r, Scale=c.S)
        o = a.n('TranslateInstances', {'Instances': o, 'Translation': a.xyz(0, 0, -a['Gömme']), 'Local Space': True})
    return a.bitir(o, Noktalar=nk)
def _kat(ad, r, eg, alt, ust, uy, gom, ob, yp): return [ad, (ad, 'COLLECTION'), (ad + ' yarıçap', 'FLOAT', r, .05, 50, 'DISTANCE', 'ölçek 1 iken kapladığı yarıçap; çakışma bundan hesaplanır'), (ad + ' sıklık', 'FLOAT', 1., 0, 1, 'FACTOR'), (ad + ' en dik', 'FLOAT', math.radians(eg), 0, math.radians(90), 'ANGLE', 'bundan dik yere konmaz'), (ad + ' alt yükseklik', 'FLOAT', -1000., None, None, 'DISTANCE'), (ad + ' üst yükseklik', 'FLOAT', 1000., None, None, 'DISTANCE'), (ad + ' yol payı', 'FLOAT', yp, 0, 100, 'DISTANCE'), (ad + ' ölçek alt', 'FLOAT', alt, .05, 10), (ad + ' ölçek üst', 'FLOAT', ust, .05, 10), (ad + ' öbek', 'FLOAT', ob, 0, 1, 'FACTOR', '1: öbek öbek toplanır')]
def dagit_agaci():
    KT = katman_agaci(); ks = (('Büyük', 1.2, 24, .85, 1.25, 0., .08, 0., 2.2), ('Orta', .7, 50, .6, 1.4, .7, .12, .3, 1.4), ('Küçük', .28, 38, .7, 1.3, .6, .02, .8, .9))
    a = Agac('GN_Dagit', [('Geometry', 'GEOMETRY'), 'Genel', ('Tohum', 'INT', 1, 0, 9999), ('Yol', 'OBJECT', None, None, None, None, 'eğri; yanına bir şey konmaz'), ('Yasak', 'COLLECTION', None, None, None, None, 'bina, su: altı ve çevresi boş kalır'), ('Zemini göster', 'BOOLEAN', True), ('Gerçek', 'BOOLEAN', False, None, None, None, 'açık: tek ağ (FBX). kapalı: örnek (Unity nokta listesi)')] + [x for k in ks for x in _kat(*k)])
    with a.bolum('Yol ve yasak'):
        yol = a.n('CurveToMesh', {'Curve': a.n('ResampleCurve', {'Curve': a.nesne(a['Yol'])['Geometry'], 'Mode': 'Length', 'Length': .5})}); yas = a.gercek(a.n('CollectionInfo', {'Collection': a['Yasak']}, transform_space='RELATIVE'))
        yol = a.n('SetPosition', {'Geometry': yol, 'Position': a.sec((r := a.n('Raycast', {'Target Geometry': a['Geometry'], 'Source Position': a.konum + (0, 0, 500.), 'Ray Direction': (0, 0, -1), 'Ray Length': 1000.}))['Is Hit'], r['Hit Position'], a.konum)})      # yol zeminin ustune iner
    once = None; hep = []
    for i, k in enumerate(ks):
        with a.bolum(k[0]):
            ad = k[0]; g = a.grup(KT, {'Zemin': a['Geometry'], 'Öncekiler': once, 'Engel': yol, 'Yasak': yas, 'Kaynak': a[ad], 'Yol payı': a[ad + ' yol payı'], 'Yarıçap': a[ad + ' yarıçap'], 'Sıklık': a[ad + ' sıklık'], 'Eğim': a[ad + ' en dik'], 'Yükseklik alt': a[ad + ' alt yükseklik'], 'Yükseklik üst': a[ad + ' üst yükseklik'], 'Ölçek alt': a[ad + ' ölçek alt'], 'Ölçek üst': a[ad + ' ölçek üst'], 'Normale uy': k[5], 'Gömme': k[6], 'Öbek': a[ad + ' öbek'], 'Tohum': a['Tohum'] + i * 100}); hep.append(g['Geometry'])
            if i < 2: n = a.yaz(g['Noktalar'], 'kat', i, 'INT'); once = n if once is None else a.birlestir(once, n)
    with a.bolum('Çıkış'):
        o = a.birlestir(*hep); o = a.sec(a['Gerçek'], a.gercek(o), o); o = a.birlestir(a.sec(a['Zemini göster'], a['Geometry'], tip='GEOMETRY'), o)
    return a.bitir(o)
