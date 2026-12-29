# -*- coding: utf-8 -*-
"""G3 Egriden modelleme, UV'siyle: cit_agaci, boru_agaci (dirsekli boru ya da direkler arasi sarkan kablo), ray_agaci.
    o = uret(cit_agaci(), 'Cit', Eğri=yol, Panel=panel, Kazık=kazik, Zemin=arazi)       # konak bos ag; egri nesne girdisinden gelir
Panel sozlesmesi: orijin basta, uzunluk +X, boy = Panel boyu, alt z=0. Kazik: orijin dipte. Zemin bossa egri yuksekligi kullanilir."""
from gn import *
def zemine(a, g, zemin, pay=0., yumusat=0):
    r = a.n('Raycast', {'Target Geometry': a.nesne(zemin)['Geometry'], 'Source Position': a.konum + (0, 0, 500.), 'Ray Direction': (0, 0, -1), 'Ray Length': 2000.})
    g = a.n('SetPosition', {'Geometry': g, 'Selection': r['Is Hit'], 'Position': r['Hit Position'] + (0, 0, pay)})
    return a.n('SetPosition', {'Geometry': g, 'Position': a.n('BlurAttribute', {'Value': a.konum, 'Iterations': yumusat}, data_type='FLOAT_VECTOR')}) if yumusat else g
def bol(a, c, aralik):                                                               # alanli Count: her egride tam oturur
    return a.n('ResampleCurve', {'Curve': c, 'Mode': 'Count', 'Count': a.en_az(a.en_cok(a.m('ROUND', a.n('SplineLength')['Length'] / aralik), 1.), 5000.) + 1.})
def supur(a, yol, kesit, karo, tur=None, olcek=1.):
    """yol + kesit (a.profil / Curve Arc) -> UV'li govde. U cevre, V boy; ikisi de metre/karo. tur: U'yu tam sayi tekrara yuvarlar (yuvarlak kesit)."""
    yol, c = a.yakala(yol, 'POINT', L=('FLOAT', a.n('SplineParameter')['Length'])); sp = a.n('SplineParameter')
    u = sp['Factor'] * tur if tur is not None else sp['Length'] / karo; kesit, k = a.yakala(kesit, 'POINT', U=('FLOAT', u))
    m = a.n('CurveToMesh', {'Curve': yol, 'Profile Curve': kesit, 'Scale': olcek}); m = a.uv(m, a.xyz(k.U, c.L / karo)); return a.n('MergeByDistance', {'Geometry': m, 'Distance': .0004})
def kapak(a, yol, kesit, karo, olcek=1.):                                            # iki uca duz kapak
    f = a.n('FillCurve', {'Curve': a.n('SetSplineCyclic', {'Curve': kesit, 'Cyclic': True})}); f = a.uv(f, a.konum / karo); R = a.n('AxesToRotation', {'Primary Axis': a.n('InputTangent'), 'Secondary Axis': a.normal}, primary_axis='Z', secondary_axis='X'); acik = ~a.n('InputSplineCyclic')
    kw = {} if isinstance(olcek, (int, float)) and olcek == 1 else dict(Scale=(olcek,) * 3 if isinstance(olcek, (int, float)) else olcek)
    return a.gercek(a.birlestir(*[a.ornekle(yol, a.n('FlipFaces', {'Mesh': f}) if b else f, Selection=a.n('CurveEndpointSelection', {'Start Size': b, 'End Size': 1 - b}) & acik, Rotation=R, **kw) for b in (1, 0)]))
def govde(a, yol, kesit, karo, tur=None, olcek=1.):                                    # supur + kapak, tek kapali kabuk; UV olceksiz kesitten
    return a.n('MergeByDistance', {'Geometry': a.birlestir(supur(a, yol, kesit, karo, tur, olcek), kapak(a, yol, kesit, karo, olcek)), 'Distance': .0008})
def cit_agaci():
    a = Agac('GN_Cit', ['Nesneler', ('Eğri', 'OBJECT'), ('Zemin', 'OBJECT', None, None, None, None, 'boşsa eğrinin yüksekliği'), ('Panel', 'OBJECT'), ('Kazık', 'OBJECT'), 'Ölçü', ('Panel boyu', 'FLOAT', 2., .1, 50, 'DISTANCE', 'panel modelinin +X boyu'), ('Köşeleri koru', 'BOOLEAN', False, None, None, None, 'düz çizgili (Poly) eğride her köşeye kazık'), 'Yıpranma', ('Eksik panel', 'FLOAT', 0., 0, 1, 'FACTOR'), ('Yatma', 'FLOAT', 0., 0, .5, 'ANGLE', 'kazık rastgele eğilir'), ('Tohum', 'INT', 0, 0, 9999)])
    with a.bolum('Kazık yerleri'):
        c = a.nesne(a['Eğri'])['Geometry']; tek = a.n('MeshToCurve', {'Mesh': a.n('SplitEdges', {'Mesh': a.n('CurveToMesh', {'Curve': c})})}); c2 = a.sec(a['Köşeleri koru'], tek, c)
        r = zemine(a, bol(a, c2, a['Panel boyu']), a['Zemin'])
        r, k = a.yakala(r, 'POINT', D=('VECTOR', a.at(a.konum, (s := a.n('OffsetPointInCurve', {'Offset': 1}))['Point Index']) - a.konum), Var=('BOOLEAN', s['Is Valid Offset']), Y=('VECTOR', a.konum), T=('VECTOR', a.n('InputTangent')))
    with a.bolum('Panel: iki kazık arasına makaslanır'):                             # X = kiris/boy, Y = Z x X, Z = dunya Z: kazik ve dikey tahta dik kalir
        p = a.ornekle(r, a.nesne(a['Panel'], True)['Geometry'], Selection=k.Var & (a.rast(0., 1., a['Tohum']) >= a['Eksik panel'])); X = k.D / a['Panel boyu']; Y = a.v('CROSS_PRODUCT', YON, k.D).birim
        M = a.n('CombineMatrix', {0: X.x, 1: X.y, 2: X.z, 4: Y.x, 5: Y.y, 6: Y.z, 8: 0., 9: 0., 10: 1., 12: k.Y.x, 13: k.Y.y, 14: k.Y.z, 15: 1.}); p = a.n('SetInstanceTransform', {'Instances': p, 'Transform': M})
    with a.bolum('Kazık'):
        n = a.n('MergeByDistance', {'Geometry': a.n('CurveToPoints', {'Curve': r}, mode='EVALUATED')['Points'], 'Distance': .02}); e = a['Yatma']; T = k.T * (1, 1, 0)
        R = a.n('AlignRotationToVector', {'Vector': T, 'Rotation': a.n('EulerToRotation', {0: a.rast((-1, -1, 0), (1, 1, 0), a['Tohum'] + 5, tip='FLOAT_VECTOR') * e})}, axis='X', pivot_axis='Z'); z = a.ornekle(n, a.nesne(a['Kazık'], True)['Geometry'], Rotation=R)
    with a.bolum('Çıkış'): g = a.gercek(a.birlestir(p, z))
    return a.bitir(g)
def boru_agaci():
    a = Agac('GN_Boru', [('Eğri', 'OBJECT'), 'Boru', ('Yarıçap', 'FLOAT', .1, .001, 10, 'DISTANCE'), ('Kenar', 'INT', 12, 3, 64), ('Dirsek', 'FLOAT', .3, 0, 20, 'DISTANCE', 'dönüş yarıçapı; boru yarıçapından büyük olsun'), ('Dirsek dilim', 'INT', 5, 1, 32), 'Kablo', ('Sarkma', 'FLOAT', 0., 0, 50, 'DISTANCE', '0 değilse eğri noktaları direk ucudur; dirsek kapanır'), ('Sarkma dilim', 'INT', 10, 2, 64), 'Flanş', ('Flanş aralığı', 'FLOAT', 2., 0, 1000, 'DISTANCE', '0: yok'), ('Flanş payı', 'FLOAT', 1.35, 1.01, 5), 'Malzeme-', ('Doku boyu', 'FLOAT', 1., .01, 100, 'DISTANCE', '1 UV kaç metre'), ('Boru malzemesi', 'MATERIAL'), ('Flanş malzemesi', 'MATERIAL')])
    with a.bolum('Yol'):
        c = a.nesne(a['Eğri'])['Geometry']; d = a.sec(a['Dirsek'] > 0., a.n('FilletCurve', {'Curve': c, 'Mode': 'Poly', 'Count': a['Dirsek dilim'], 'Radius': a.en_cok(a['Dirsek'], a['Yarıçap'] * 1.05), 'Limit Radius': True}), c)
        n = a['Sarkma dilim']; s = a.n('SubdivideCurve', {'Curve': a.n('CurveSplineType', {'Curve': c}, spline_type='POLY'), 'Cuts': n - 1}); t = a.n('SplineParameter')['Index'] / n; t = a.m('FRACT', t + 1e-5)
        s = a.n('SetPosition', {'Geometry': s, 'Offset': a.xyz(0, 0, t * (1. - t) * -4. * a['Sarkma'])}); y = a.sec(a['Sarkma'] > 0., s, d); y = a.n('SetCurveNormal', {'Curve': y, 'Mode': 'Minimum Twist'})
    with a.bolum('Gövde ve UV'):
        k = a.n('CurveArc', {'Resolution': a['Kenar'] + 1, 'Radius': a['Yarıçap'], 'Sweep Angle': math.tau}, mode='RADIUS')['Curve']; tur = a.en_cok(a.m('ROUND', a['Yarıçap'] * math.tau / a['Doku boyu']), 1.)
        g = a.malzeme(govde(a, y, k, a['Doku boyu'], tur), a['Boru malzemesi'])
    with a.bolum('Flanş'):
        f = a.n('MeshCylinder', {'Vertices': a['Kenar'], 'Radius': a['Yarıçap'] * a['Flanş payı'], 'Depth': a['Yarıçap'] * .5}); f = a.uv(f['Mesh'], f['UV Map']); q = bol(a, y, a.en_cok(a['Flanş aralığı'], .05)); R = a.n('AxesToRotation', {'Primary Axis': a.n('InputTangent'), 'Secondary Axis': a.normal}, primary_axis='Z', secondary_axis='X')
        f = a.malzeme(a.gercek(a.ornekle(q, f, Rotation=R, Selection=a['Flanş aralığı'] > 0.)), a['Flanş malzemesi'])
    with a.bolum('Çıkış'): g = a.yumusak(a.birlestir(g, f), math.radians(40))
    return a.bitir(g)
RAY = [(-.075, 0), (.075, 0), (.075, .02), (.018, .035), (.018, .105), (.04, .115), (.04, .15), (-.04, .15), (-.04, .115), (-.018, .105), (-.018, .035), (-.075, .02)]
def ray_agaci():
    a = Agac('GN_Ray', ['Nesneler', ('Eğri', 'OBJECT'), ('Zemin', 'OBJECT'), 'Ölçü', ('Açıklık', 'FLOAT', 1., .2, 5, 'DISTANCE'), ('Parça boyu', 'FLOAT', .5, .1, 10, 'DISTANCE', 'rayın kesit aralığı; LOD için büyüt'), ('Travers aralığı', 'FLOAT', .6, .15, 10, 'DISTANCE'), ('Travers eni', 'FLOAT', .2, .02, 2, 'DISTANCE'), ('Bozukluk', 'FLOAT', .3, 0, 1, 'FACTOR'), ('Tohum', 'INT', 0, 0, 9999), 'Malzeme-', ('Doku boyu', 'FLOAT', 1., .01, 100, 'DISTANCE'), ('Metal', 'MATERIAL'), ('Ahşap', 'MATERIAL')])
    with a.bolum('Yol'):
        y = bol(a, a.nesne(a['Eğri'])['Geometry'], a['Parça boyu']); yan = a.v('CROSS_PRODUCT', a.n('InputTangent'), YON).birim; Z = []      # yan yamacta gomulmesin: sol, orta, sag zeminin en yuksegi
        for s in (-.85, 0., .85): r = a.n('Raycast', {'Target Geometry': a.nesne(a['Zemin'])['Geometry'], 'Source Position': a.konum + yan * (a['Açıklık'] * s) + (0, 0, 500.), 'Ray Direction': (0, 0, -1), 'Ray Length': 2000.}); Z.append(a.sec(r['Is Hit'], r['Hit Position'].z + .06, a.sec(a.n('Raycast', {'Target Geometry': a.nesne(a['Zemin'])['Geometry'], 'Source Position': a.konum + (0, 0, 500.), 'Ray Direction': (0, 0, -1), 'Ray Length': 2000.})['Is Hit'], -1e4, a.konum.z)))
        p = a.konum; y = a.n('SetPosition', {'Geometry': y, 'Position': a.xyz(p.x, p.y, a.en_cok(*Z))}); y = a.n('SetPosition', {'Geometry': y, 'Position': a.n('BlurAttribute', {'Value': a.konum, 'Iterations': 4}, data_type='FLOAT_VECTOR')}); y = a.n('SetCurveNormal', {'Curve': y, 'Mode': 'Z Up'}); y, k = a.yakala(y, 'POINT', Yan=('VECTOR', a.v('CROSS_PRODUCT', a.n('InputTangent'), YON).birim))
    with a.bolum('Raylar'):
        w = a['Açıklık'] * .5; pr = a.profil(RAY); L = [a.n('SetPosition', {'Geometry': y, 'Offset': k.Yan * (w * s) + (0, 0, .07)}) for s in (1., -1.)]
        g = a.malzeme(a.birlestir(*[govde(a, l, pr, a['Doku boyu']) for l in L]), a['Metal'])
    with a.bolum('Traversler'):
        t = bol(a, y, a['Travers aralığı']); b = a['Bozukluk']; x = a.n('MeshCube', {'Size': a.xyz(a['Açıklık'] * 1.7, a['Travers eni'], .14)}); x = a.kutu_uv(x['Mesh'], a['Doku boyu'])
        R = a.n('AxesToRotation', {'Primary Axis': a.v('CROSS_PRODUCT', a.n('InputTangent'), YON), 'Secondary Axis': a.n('InputTangent')}, primary_axis='X', secondary_axis='Y'); R = a.n('RotateRotation', {'Rotation': R, 'Rotate By': a.n('EulerToRotation', {0: a.rast((-.05, -.03, -.16), (.05, .03, .16), a['Tohum'], tip='FLOAT_VECTOR') * b})}, rotation_space='LOCAL')
        o = a.ornekle(t, x, Rotation=R, Scale=a.kar(b, (1, 1, 1), a.rast((.88, .85, .85), (1.08, 1.15, 1.), a['Tohum'] + 3, tip='FLOAT_VECTOR'))); o = a.malzeme(a.gercek(o), a['Ahşap'])
    with a.bolum('Çıkış'): g = a.yumusak(a.birlestir(g, o), math.radians(35))
    return a.bitir(g)
