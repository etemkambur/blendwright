# -*- coding: utf-8 -*-
"""G7 Matris ve topoloji: merdiven_agaci (Accumulate Field Transform: her basamak oncekinin uzerine; sarmal ya da duz), panel_agaci (yuz -> cerceveli panel + koselere civata)."""
from gn import *
from egri import govde
def merdiven_agaci():
    a = Agac('GN_Merdiven', ['Basamak', ('Basamak', 'INT', 16, 1, 300), ('Yükseklik', 'FLOAT', .18, .01, 2, 'DISTANCE'), ('Dönüş', 'FLOAT', math.radians(20), -1.5, 1.5, 'ANGLE', 'basamak başına; 0: düz merdiven'), ('İlerleme', 'FLOAT', 0., 0, 3, 'DISTANCE', 'basamak başına ileri; düz merdivende 0.28'), ('İç yarıçap', 'FLOAT', .12, 0, 20, 'DISTANCE'), ('Genişlik', 'FLOAT', 1.1, .1, 20, 'DISTANCE'), ('Kalınlık', 'FLOAT', .06, .01, 1, 'DISTANCE'), ('Yan kiriş', 'BOOLEAN', True), 'Korkuluk', ('Korkuluk', 'BOOLEAN', True), ('Korkuluk boyu', 'FLOAT', .95, .1, 3, 'DISTANCE'), 'Malzeme-', ('Ahşap', 'MATERIAL'), ('Metal', 'MATERIAL')])
    with a.bolum('Basamak matrisi: öncekilerin çarpımı'):
        n = a['Basamak']; M = a.n('CombineTransform', {'Translation': a.xyz(0, a['İlerleme'], a['Yükseklik']), 'Rotation': a.n('AxisAngleToRotation', {'Axis': YON, 'Angle': a['Dönüş']})}); T = a.n('AccumulateField', {0: M}, data_type='TRANSFORM', domain='POINT')['Trailing']
        p, c0 = a.yakala(a.n('Points', {'Count': n}), 'POINT', M=('MATRIX', T)); s = a.n('SeparateTransform', {0: c0.M}); p = a.n('SetPosition', {'Geometry': p, 'Position': s['Translation']})
    with a.bolum('Basamak parçası'):
        r0, w, h = a['İç yarıçap'], a['Genişlik'], a['Yükseklik']; b = a.n('MeshCube', {'Size': (1, 1, 1)})['Mesh']; q = a.konum; x = r0 * .8 + (q.x + .5) * (w + r0 * .2); yar = a.en_cok(x * a.m('TANGENT', abs(a['Dönüş']) * .5) * 1.12, a.en_cok(a['İlerleme'] * .56, .06))
        b = a.n('SetPosition', {'Geometry': b, 'Position': a.xyz(x, q.y * 2. * yar, (q.z - .5) * a['Kalınlık'] + h)}); b = a.malzeme(a.kutu_uv(b), a['Ahşap'])
        d = a.n('MeshCylinder', {'Vertices': 6, 'Radius': .016, 'Depth': a['Korkuluk boyu']}); d = a.uv(d['Mesh'], d['UV Map']); d = a.malzeme(a.n('Transform', {'Geometry': d, 'Translation': a.xyz(r0 + w - .05, 0, h + a['Korkuluk boyu'] * .5)}), a['Metal']); b = a.birlestir(b, a.sec(a['Korkuluk'], d, tip='GEOMETRY')); g = a.gercek(a.ornekle(p, b, Rotation=s['Rotation']))
    with a.bolum('Tırabzan ve göbek'):
        e = a.n('SetPosition', {'Geometry': p, 'Position': a.n('TransformPoint', {0: a.xyz(r0 + w - .05, 0, h + a['Korkuluk boyu']), 1: c0.M})}); e = a.n('PointsToCurves', {'Points': e}); e = a.n('SetCurveNormal', {'Curve': e, 'Mode': 'Z Up'}); e = a.malzeme(govde(a, e, a.profil([(-.03, -.02), (.03, -.02), (.03, .015), (0, .03), (-.03, .015)]), .5), a['Metal'])
        def kiris(x):                                                                     # basamak uclarini tasiyan yan kiris
            c = a.n('PointsToCurves', {'Points': a.n('SetPosition', {'Geometry': p, 'Position': a.n('TransformPoint', {0: a.xyz(x, 0, h - a['Kalınlık']), 1: c0.M})})}); c = a.n('SetCurveNormal', {'Curve': c, 'Mode': 'Z Up'}); return a.malzeme(govde(a, c, a.profil([(-.03, -.13), (.03, -.13), (.03, .02), (-.03, .02)]), .5), a['Metal'])
        duz = r0 <= .001; ks = a.birlestir(kiris(r0 + w - .05), a.sec(duz, kiris(r0 + .05), tip='GEOMETRY')); ks = a.sec((n > 1) & a['Yan kiriş'], ks, tip='GEOMETRY')
        k = a.n('MeshCylinder', {'Vertices': 12, 'Radius': a.en_cok(r0, .001), 'Depth': n * h}); k = a.uv(k['Mesh'], k['UV Map']); k = a.malzeme(a.n('Transform', {'Geometry': k, 'Translation': a.xyz(0, 0, n * h * .5)}), a['Metal'])
        g = a.birlestir(g, ks, a.sec(a['Korkuluk'] & (n > 1), e, tip='GEOMETRY'), a.sec((r0 > .001) & (abs(a['Dönüş']) > .001), k, tip='GEOMETRY'))
    with a.bolum('Çıkış'): g = a.yumusak(g, math.radians(35))
    return a.bitir(g)
def panel_agaci():
    a = Agac('GN_PanelCivata', [('Geometry', 'GEOMETRY'), 'Panel', ('Çerçeve', 'FLOAT', .08, 0, 5, 'DISTANCE', 'kenardan içeri, metre'), ('Derinlik', 'FLOAT', .03, -1, 1, 'DISTANCE', 'eksi: içeri gömülür'), ('En küçük yüz', 'FLOAT', .05, 0, 100, None, 'm²; küçüğüne panel açılmaz'), 'Cıvata', ('Cıvata', 'BOOLEAN', True), ('Cıvata yarıçapı', 'FLOAT', .022, .001, 1, 'DISTANCE'), ('Cıvata boyu', 'FLOAT', .018, .001, 1, 'DISTANCE'), ('Kenar payı', 'FLOAT', .06, 0, 5, 'DISTANCE'), ('Tohum', 'INT', 0), ('Cıvata malzemesi', 'MATERIAL')])
    with a.bolum('Panel'):                                                              # olcek degil metre: ince uzun yuzde cerceve esit kalir
        k = a.n('ExtrudeMesh', {'Mesh': a['Geometry'], 'Selection': (a.n('InputMeshFaceArea') >= a['En küçük yüz']), 'Offset Scale': 0.}, mode='FACES')
        def kose(i): return a.at(a.konum, a.n('VertexOfCorner', {0: a.n('OffsetCornerInFace', {'Corner Index': a.sira, 'Offset': i})}))
        def ice(pay):                                                                   # aciortay: pay / sin(yarim aci)
            p = kose(0); u, v = (kose(1) - p).birim, (kose(-1) - p).birim; s = a.m('SQRT', a.en_cok((1. - u.nokta(v)) * .5, .04)); return p + (u + v).birim * (pay / s)
        ek = a.n('InputMeshEdgeVertices'); boy = a.v('DISTANCE', ek['Position 1'], ek['Position 2']); ky = a.n('FieldMinAndMax', {'Value': a.at(boy, a.n('EdgesOfCorner', {0: a.sira})['Next Edge Index'], 'EDGE'), 'Group ID': a.n('FaceOfCorner', {0: a.sira})['Face Index']}, data_type='FLOAT', domain='CORNER')['Min']
        pay = a.en_az(a['Çerçeve'], ky * .4); m, c = a.yakala(k['Mesh'], 'CORNER', P=('VECTOR', ice(pay)), K=('FLOAT', ky)); ust = k['Top']
        P = a.n('FieldOnDomain', {'Value': a.sec(a.n('FieldOnDomain', {'Value': ust}, data_type='BOOLEAN', domain='FACE'), c.P, a.konum)}, data_type='FLOAT_VECTOR', domain='CORNER'); koc = a.at(P, a.n('CornersOfVertex', {'Vertex Index': a.sira, 'Weights': a.sec(a.at(ust, a.n('FaceOfCorner', {0: a.sira})['Face Index'], 'FACE', 'BOOLEAN'), 0., 1.)})['Corner Index'], 'CORNER')
        m = a.n('SetPosition', {'Geometry': m, 'Selection': ust, 'Position': koc}); e = a.n('ExtrudeMesh', {'Mesh': m, 'Selection': ust, 'Offset Scale': a['Derinlik']}, mode='FACES')
        g = a.kutu_uv(e['Mesh'])
    with a.bolum('Cıvata: yüz köşesi başına bir nokta'):
        u = a.n('SeparateGeometry', {'Geometry': e['Mesh'], 'Selection': e['Top']}, domain='FACE')['Selection']; i = a.sira; al = lambda x: a.n('SampleIndex', {'Geometry': u, 'Value': x, 'Index': i}, data_type='FLOAT_VECTOR', domain='CORNER')
        yk = a.at(boy, a.n('EdgesOfCorner', {0: a.sira})['Next Edge Index'], 'EDGE'); kp = a.en_az(a['Kenar payı'], yk * .3); N = a.at(a.n('InputNormal')['True Normal'], a.n('FaceOfCorner', {0: a.sira})['Face Index'], 'FACE'); t = a.n('Points', {'Count': a.n('AttributeDomainSize', {'Geometry': u})['Face Corner Count'], 'Position': al(ice(kp))})
        R = a.n('AxesToRotation', {'Primary Axis': al(N), 'Secondary Axis': al((kose(1) - kose(0)).birim)}, primary_axis='Z', secondary_axis='X'); R = a.n('RotateRotation', {'Rotation': R, 'Rotate By': a.n('AxisAngleToRotation', {'Axis': YON, 'Angle': a.rast(0., math.tau, a['Tohum'])})}, rotation_space='LOCAL')
        b = a.n('MeshCylinder', {'Vertices': 6, 'Radius': a['Cıvata yarıçapı'], 'Depth': a['Cıvata boyu']}); b = a.n('DeleteGeometry', {'Geometry': a.uv(b['Mesh'], b['UV Map'] * (a['Cıvata yarıçapı'] * 4.)), 'Selection': b['Bottom']}, domain='FACE'); b = a.malzeme(a.n('Transform', {'Geometry': b, 'Translation': a.xyz(0, 0, a['Cıvata boyu'] * .5)}), a['Cıvata malzemesi'])
        b = a.gercek(a.ornekle(t, b, Rotation=R, Selection=a['Cıvata']))
    with a.bolum('Çıkış'): g = a.birlestir(g, b)
    return a.bitir(g)
