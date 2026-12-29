# -*- coding: utf-8 -*-
"""Iskele yurume yolu: o = uret(iskele_agaci(), 'Iskele', Eğri=yol, Genişlik=1.6, Tahta_malzemesi=m1, Direk_malzemesi=m2)
Egri = guverte ustunun orta cizgisi. Her tahta iki bolme cizgisi arasina kama gibi oturur; yumusak donuste ust uste binmez.
Kusurlar: 90 derece kosede tahtalar biner (uyarir; yay kullan), direk boyu sabit (zemini okumaz), dik egride anlamsiz.
Yeni agac icin de ornek: bol -> yakala -> ornekle -> gercek -> yakalanan degerle SetPosition."""
from gn import *
from egri import bol, govde
def iskele_agaci():
    a = Agac('GN_Iskele', [
        ('Eğri', 'OBJECT', None, None, None, None, 'güverte üstünün orta çizgisi; keskin köşe yerine yay kullan'),
        'Tahta', ('Genişlik', 'FLOAT', 1.6, .3, 20, 'DISTANCE', 'yürüme yolunun eni'), ('Tahta eni', 'FLOAT', .16, .03, 2, 'DISTANCE', 'yol boyunca; tam sayıya otursun diye biraz oynar'),
        ('Boşluk', 'FLOAT', .015, 0, .5, 'DISTANCE', 'iki tahta arası, yolun ortasında'), ('Tahta kalınlığı', 'FLOAT', .045, .01, .5, 'DISTANCE'),
        ('Eğim', 'FLOAT', math.radians(1), 0, math.radians(15), 'ANGLE', 'tahta başına rastgele yatma'), ('Kayma', 'FLOAT', .04, 0, .5, 'DISTANCE', 'tahta başına yana rastgele kayma'),
        'Direk', ('Direk aralığı', 'FLOAT', 2., .3, 50, 'DISTANCE'), ('Direk boyu', 'FLOAT', 3., .2, 30, 'DISTANCE', 'tepeden dibe'), ('Direk üstü', 'FLOAT', .4, 0, 5, 'DISTANCE', 'güvertenin üstünde kalan'),
        ('Direk yarıçapı', 'FLOAT', .09, .01, 1, 'DISTANCE'), ('Direk kenarı', 'INT', 10, 3, 32), ('Yatma', 'FLOAT', math.radians(2), 0, .5, 'ANGLE', 'direk rastgele eğilir'), ('Kirişler', 'BOOLEAN', True, None, None, None, 'altta iki boy kirişi, direk çiftlerinde enine kiriş'),
        ('Tohum', 'INT', 0, 0, 9999),
        'Malzeme-', ('Doku boyu', 'FLOAT', 1., .01, 100, 'DISTANCE', '1 UV kaç metre'), ('Tahta malzemesi', 'MATERIAL'), ('Direk malzemesi', 'MATERIAL')])
    teg = lambda: a.n('InputTangent')
    def yan(T): return a.sec((T * (1., 1., 0.)).boy > .001, T.capraz(YON).birim, (1., 0., 0.))        # dik egride sifira dusmesin
    with a.bolum('Tahta bölmeleri'):
        c = a.nesne(a['Eğri'])['Geometry']; w, bs, tk = a['Genişlik'], a['Boşluk'], a['Tahta kalınlığı']; r = bol(a, c, a['Tahta eni'] + bs)
        o = a.n('OffsetPointInCurve', {'Offset': 1}); j = o['Point Index']; P0 = a.konum; P1 = a.at(P0, j); S0 = yan(teg()); S1 = a.at(S0, j); T = (P1 - P0).birim; t0 = a['Tohum']
        r, k = a.yakala(r, 'POINT', Var=('BOOLEAN', o['Is Valid Offset']), M=('VECTOR', (P0 + P1) * .5), T=('VECTOR', T), S=('VECTOR', yan(T)), D=('FLOAT', (P1 - P0).boy), K=('FLOAT', (S1 - S0).nokta(T)),
                        R=('VECTOR', a.rast((-1, -1, -1), (1, 1, 1), t0, tip='FLOAT_VECTOR')), Kay=('FLOAT', a.rast(-1., 1., t0 + 1)), Ton=('FLOAT', a.rast(0., 1., t0 + 2)))
        dar = a.n('AttributeStatistic', {'Geometry': r, 'Selection': k.Var, 'Attribute': k.D - abs(k.K) * w * .5}, data_type='FLOAT', domain='POINT')['Min']
        var = a.n('AttributeDomainSize', {'Geometry': r}, component='CURVE')['Point Count'] > 1
    with a.bolum('Tahta parçası'):
        en = a['Tahta eni']; pah = a.en_az(.008, tk * .3, en * .3); kr = a.profil([(1, -.5), (1, .5), (.5, 1), (-.5, 1), (-1, .5), (-1, -.5), (-.5, -1), (.5, -1)]); p = a.konum
        f = lambda v, y: a.m('SIGN', v) * (y * .5 - a.sec(abs(v) < .75, pah, 0.)); kr = a.n('SetPosition', {'Geometry': kr, 'Position': a.xyz(f(p.x, en), f(p.y, tk))})
        cz = a.n('SetCurveNormal', {'Curve': a.n('CurvePrimitiveLine', {'Start': a.xyz(w * -.5), 'End': a.xyz(w * .5)}), 'Mode': 'Z Up'})
        th, q = a.yakala(a.malzeme(govde(a, cz, kr, a['Doku boyu']), a['Tahta malzemesi']), 'POINT', Q=('VECTOR', a.konum))
    with a.bolum('Diz, kama yap, oynat'):
        g = a.gercek(a.ornekle(r, th, Selection=k.Var)); x, y, z = q.Q.x, q.Q.y / en, q.Q.z; e = a['Eğim']
        boyu = y * a.en_cok(k.D + x * k.K - bs, .02) + x * (k.R.z * a.en_az(e * .5, bs * .6 / w))                    # planda donme bosluga sigacak kadar
        dik = z - tk * .5 + x * a.m('TANGENT', k.R.x * e) + q.Q.y * a.m('TANGENT', k.R.y * e)
        g = a.n('SetPosition', {'Geometry': g, 'Position': k.M + k.S * (x + k.Kay * a['Kayma']) + k.T * boyu + k.S.capraz(k.T) * dik})
        g = a.uv(g, a.oku('UVMap', 'FLOAT_VECTOR') + a.xyz(k.Ton * 7.3, k.R.x * 3.1)); g = a.renk(g, k.Ton)
        g = a.uyari(var & (dar < bs + .02), 'Dönüş çok dar: iç kenarda tahtalar üst üste biner. Eğriyi yumuşat ya da genişliği azalt', g)
    with a.bolum('Boy kirişleri'):
        b, s = a.yakala(bol(a, c, .4), 'POINT', S=('VECTOR', yan(teg()))); b = a.n('SetCurveNormal', {'Curve': b, 'Mode': 'Z Up'}); kx = a.en_cok(w * .5 - .2, w * .25); kk = a.profil([(-.04, -.07), (.04, -.07), (.04, .07), (-.04, .07)])
        ks = a.birlestir(*[govde(a, a.n('SetPosition', {'Geometry': b, 'Offset': s.S * (kx * i) + a.xyz(0, 0, -(tk + .08))}), kk, a['Doku boyu']) for i in (1., -1.)])
    with a.bolum('Direkler ve enine kiriş'):
        rr, h = a['Direk yarıçapı'], a['Direk boyu']; ust = a.en_az(a['Direk üstü'], h * .9); ox = w * .5 + a['Kayma'] + rr + .005
        d, s = a.yakala(bol(a, c, a['Direk aralığı']), 'POINT', S=('VECTOR', yan(teg())))
        dk = govde(a, a.n('CurvePrimitiveLine', {'Start': a.xyz(0, 0, ust - h), 'End': a.xyz(0, 0, ust)}), a.n('CurveArc', {'Resolution': a['Direk kenarı'] + 1, 'Radius': rr, 'Sweep Angle': math.tau}, mode='RADIUS')['Curve'], a['Doku boyu'], a.en_cok(a.m('ROUND', rr * math.tau / a['Doku boyu']), 1.))
        D = []
        for i, sg in enumerate((1., -1.)):
            u = a.n('SetPosition', {'Geometry': d, 'Offset': s.S * (ox * sg) + a.xyz(0, 0, a.rast(-.05, .05, t0 + 20 + i))})
            D.append(a.ornekle(u, dk, Rotation=a.n('EulerToRotation', {0: a.rast((-1, -1, -3), (1, 1, 3), t0 + 30 + i, tip='FLOAT_VECTOR') * a.xyz(a['Yatma'], a['Yatma'], 1.)})))
        en_k = a.kutu_uv(a.n('MeshCube', {'Size': a.xyz(ox * 2., .09, .12)})['Mesh'], a['Doku boyu'])
        en_k = a.gercek(a.ornekle(a.n('SetPosition', {'Geometry': d, 'Offset': a.xyz(0, 0, -(tk + .21))}), en_k, Rotation=a.n('AxesToRotation', {'Primary Axis': s.S, 'Secondary Axis': YON}, primary_axis='X', secondary_axis='Z')))
        dd = a.birlestir(a.gercek(a.birlestir(*D)), a.sec(a['Kirişler'], a.birlestir(ks, en_k), tip='GEOMETRY')); dd = a.malzeme(dd, a['Direk malzemesi'])
    with a.bolum('Çıkış'): g = a.yumusak(a.birlestir(g, dd), math.radians(40))
    return a.bitir(g)
