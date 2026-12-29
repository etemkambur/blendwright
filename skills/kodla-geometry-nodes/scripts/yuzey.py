# -*- coding: utf-8 -*-
"""G4 Yuzey: birikme_agaci = kar, toz, yosun ortusu. Ustu acik ve yone bakan yere kalin, kenarda sifira inen ayri kabuk koyar; Col.R = birikme (malzemeye gider).
    o = uret(birikme_agaci(), 'Kar', mesh, Kalınlık=.08, Malzeme=kar)
Puruzsuz sinir hilesi: kabugun kenari yuzeyin ALTINA batar, gorunen cizgi kesisimdir; ucgen kenari gorunmez."""
from gn import *
def birikme_agaci():
    a = Agac('GN_Birikme', [('Geometry', 'GEOMETRY'), 'Birikme', ('Kalınlık', 'FLOAT', .08, 0, 5, 'DISTANCE'), ('Yön', 'VECTOR', (0, 0, 1), None, None, None, 'kar (0,0,1); yosun: nemli yan'), ('En dik', 'FLOAT', math.radians(50), 0, math.radians(170), 'ANGLE', 'yönden bu kadar sapan yüzde tutmaz'), ('Geçiş', 'FLOAT', math.radians(22), .01, 2, 'ANGLE'), ('Dağınıklık', 'FLOAT', .35, 0, 2, 'FACTOR'), ('Leke boyu', 'FLOAT', .5, .01, 50, 'DISTANCE'), 'Siper', ('Siper uzaklığı', 'FLOAT', 3., 0, 100, 'DISTANCE', 'bu yakınlıkta üstü kapalıysa birikmez; 0: kapalı'), 'Ağ', ('Eşit ağ', 'BOOLEAN', True, None, None, None, 'örtü kapalı ağdan eşit aralıkla yeniden örülür; açık ağda kapat'), ('Karo', 'FLOAT', .07, .005, 10, 'DISTANCE', 'eşit ağda örgü aralığı'), ('Bölme', 'INT', 3, 0, 6, None, 'eşit ağ kapalıyken; her artış üçgeni 4 katlar'), ('Yumuşatma', 'INT', 2, 0, 20), ('Tohum', 'FLOAT', 0.), ('Malzeme', 'MATERIAL')])
    def maske(pay):
        N = a.normal; p = a.konum; Y = a['Yön'].birim; ac = a.m('ARCCOSINE', a.en_cok(a.en_az(N.nokta(Y), 1.), -1.)); n = a.gurultu(p, 1. / a['Leke boyu'], 3., w=a['Tohum'])
        m = a.aralik(ac + n * a['Dağınıklık'], a['En dik'], a['En dik'] - a['Geçiş'], tip='SMOOTHSTEP'); r = a.n('Raycast', {'Target Geometry': a['Geometry'], 'Source Position': p + (N + Y) * pay, 'Ray Direction': Y, 'Ray Length': a.en_cok(a['Siper uzaklığı'], .0001)})
        return a.sec(r['Is Hit'] & (a['Siper uzaklığı'] > 0.), 0., m)
    with a.bolum('Gövde: maske rengi'): t = a.renk(a['Geometry'], maske(.01))
    with a.bolum('Örtü ağı ve maske'):
        k = a.n('BoundBox', {'Geometry': a['Geometry']}); e = k['Max'] - k['Min']; L = a.en_cok(e.x, e.y, e.z); v = a.en_cok(a.en_az(a['Karo'], L / 24.), L / 160., .0005)       # 24-160 karo: ne donsun ne kucuk nesnede kaybolsun
        q = a.n('GridToMesh', {'Grid': a.n('MeshToSDFGrid', {'Mesh': a['Geometry'], 'Voxel Size': v, 'Band Width': 3}), 'Threshold': 0., 'Adaptivity': 0.})
        s = a.sec(a['Eşit ağ'], a.kutu_uv(q), a.n('SubdivideMesh', {'Mesh': a['Geometry'], 'Level': a['Bölme']}), 'GEOMETRY'); m = a.n('BlurAttribute', {'Value': maske(a.sec(a['Eşit ağ'], v, .01)), 'Iterations': a['Yumuşatma']}, data_type='FLOAT'); s, c = a.yakala(s, 'POINT', M=('FLOAT', m), N=('VECTOR', a.normal))
        s = a.n('DeleteGeometry', {'Geometry': s, 'Selection': a.n('FieldOnDomain', {'Value': c.M}, data_type='FLOAT', domain='FACE') < .02}, domain='FACE')
    with a.bolum('Kalınlık'):
        k = a['Kalınlık']; h = a.m('SQRT', a.aralik(c.M, 0., 1., tip='SMOOTHSTEP')) * 1.12 - .12; yn = a.kar(.6, c.N, a['Yön'].birim); s = a.n('SetPosition', {'Geometry': s, 'Offset': yn * (h * k)}); s = a.malzeme(a.renk(s, c.M), a['Malzeme']); s = a.yumusak(s)
    with a.bolum('Çıkış'): g = a.birlestir(t, a.sec(k > 0., s, tip='GEOMETRY'))
    return a.bitir(g)
