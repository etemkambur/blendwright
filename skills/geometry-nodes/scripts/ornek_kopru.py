# -*- coding: utf-8 -*-
"""Asma halat kopru: uzunluk, sarkma ve tahta sayisi sonradan degisir; yamuk tahtalar, burgulu halat, direkler ve gergiler.
    python blender_sira.py -- --factory-startup --python-exit-code 1 -P ornek_kopru.py -- <klasor> [en]
Klasore kopru.blend (modifier canli), SM_Kopru.fbx ve kopru.png yazar. 'en': girdi adlari ve uyarilar Ingilizce. Modulden: o = uret(kopru_agaci(), 'Kopru', Uzunluk=12, Ahşap=m1, Halat=m2)
Sinirlar: LOD yok, carpisma yok, Unity'de denenmedi; iki uc ayni yukseklikte, kopru X boyunca duz; FBX'e duz renk ve kose rengi gider, doku yok.

EN: a hanging rope bridge whose length, sag and plank count stay adjustable; uneven planks, twisted rope, posts and back stays.
Writes kopru.blend (live modifier), SM_Kopru.fbx and kopru.png into the folder. 'en': English input names and warnings.
Limits: no LOD, no collision, not tried in Unity; both ends at the same height, straight along X; the FBX carries flat colours and vertex colour, no textures."""
import sys, os, math; sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gn import *
from egri import govde

def kopru_agaci():
    a = Agac('GN_Kopru', [
        'Köprü', ('Uzunluk', 'FLOAT', 12., 2, 80, 'DISTANCE', 'direkten direğe'), ('Sarkma', 'FLOAT', .9, 0, 10, 'DISTANCE', 'ortadaki çöküş'),
        ('Tahta sayısı', 'INT', 38, 3, 300), ('Genişlik', 'FLOAT', 1.3, .5, 6, 'DISTANCE'), ('Boşluk', 'FLOAT', .05, 0, .3, 'DISTANCE'),
        ('Tahta kalınlığı', 'FLOAT', .06, .02, .3, 'DISTANCE'), ('Düzensizlik', 'FLOAT', 1., 0, 2, '', '0 = fabrika çıkışı'), ('Tohum', 'INT', 3, 0, 9999),
        'Halatlar', ('Korkuluk yüksekliği', 'FLOAT', 1.05, .4, 3, 'DISTANCE'), ('Halat yarıçapı', 'FLOAT', .035, .008, .2, 'DISTANCE'), ('Askı aralığı', 'INT', 3, 1, 50, '', 'iki dikey halat arasındaki tahta sayısı'),
        'Malzemeler', ('Ahşap', 'MATERIAL'), ('Halat', 'MATERIAL')])
    L, sark, n, w = a['Uzunluk'], a['Sarkma'], a['Tahta sayısı'], a['Genişlik']; bos, tk, U, t0 = a['Boşluk'], a['Tahta kalınlığı'], a['Düzensizlik'], a['Tohum']
    boy, rr = a['Korkuluk yüksekliği'], a['Halat yarıçapı']
    tek = lambda s: a.rast(-1., 1., t0 + s, kimlik=0)                                    # herkese TEK sayi; kimliksiz a.rast nokta basina verir
    with a.bolum('Sarkma eğrisi'):
        cizgi = a.n('ResampleCurve', {'Curve': a.n('CurvePrimitiveLine', {'Start': a.xyz(L * -.5), 'End': a.xyz(L * .5)}), 'Mode': 'Count', 'Count': 161})
        t = a.n('SplineParameter')['Factor']; orta = a.n('SetPosition', {'Geometry': cizgi, 'Offset': a.xyz(0, 0, t * (1. - t) * sark * -4.)})
    with a.bolum('Tahta bölmeleri'):
        r = a.n('ResampleCurve', {'Curve': orta, 'Mode': 'Count', 'Count': n + 1}); o = a.n('OffsetPointInCurve', {'Offset': 1}); P0 = a.konum; P1 = a.at(P0, o['Point Index'])
        r, k = a.yakala(r, 'POINT', Var=('BOOLEAN', o['Is Valid Offset']), M=('VECTOR', (P0 + P1) * .5), T=('VECTOR', (P1 - P0).birim), D=('FLOAT', (P1 - P0).boy),
                        R=('VECTOR', a.rast((-1, -1, -1), (1, 1, 1), t0, tip='FLOAT_VECTOR')), Kay=('FLOAT', a.rast(-1., 1., t0 + 1)), Ton=('FLOAT', a.rast(0., 1., t0 + 2)),
                        W=('FLOAT', a.rast(-1., 1., t0 + 3)), Z=('FLOAT', a.rast(-1., 1., t0 + 4)))
    with a.bolum('Tahta parçası'):                                                       # birim parca: en, boy, yukseklik -.5 .. .5
        kesit = a.profil([(1, -.5), (1, .5), (.8, 1), (-.8, 1), (-1, .5), (-1, -.5), (-.8, -1), (.8, -1)]); p = a.konum; f = lambda v: a.m('SIGN', v) * (.5 - a.sec(abs(v) < .9, .012, 0.))
        kesit = a.n('SetPosition', {'Geometry': kesit, 'Position': a.xyz(f(p.x), f(p.y))})
        cz = a.n('SetCurveNormal', {'Curve': a.n('ResampleCurve', {'Curve': a.n('CurvePrimitiveLine', {'Start': (-.5, 0, 0), 'End': (.5, 0, 0)}), 'Mode': 'Count', 'Count': 6}), 'Mode': 'Z Up'})
        parca, q = a.yakala(govde(a, cz, kesit, 1.), 'POINT', Q=('VECTOR', a.konum)); parca, yz = a.yakala(parca, 'FACE', Uc=('BOOLEAN', abs(a.normal.x) > .9))
    with a.bolum('Dizim'):
        g = a.gercek(a.ornekle(r, parca, Selection=k.Var)); x, y, z = q.Q.x, q.Q.y, q.Q.z
        derin = a.en_cok(k.D - bos * (1. + k.W * U * .5), .03); yirtik = a.gurultu(a.xyz(x * 3., k.Ton * 40., z * 2.), 1., 2.) * U
        en = x * w * (1. + k.R.x * U * .06) + k.Kay * U * .045 + a.m('SIGN', x) * a.sec(abs(x) > .49, yirtik * .06, 0.)
        ileri = y * derin + x * k.R.z * a.en_az(bos * 1.2, .05) * U
        ust = z * tk * (1. + k.R.y * U * .2) - tk * .5 + x * k.R.x * U * .035 + y * k.R.y * U * .02 + k.Z * U * .012 + yirtik * .012
        yan = a.xyz(0, -1, 0); g = a.n('SetPosition', {'Geometry': g, 'Position': k.M + yan * en + k.T * ileri + yan.capraz(k.T) * ust})
        g = a.uv(g, a.sec(yz.Uc, a.xyz(ileri + k.Ton * 5.1, ust), a.xyz(en + k.Ton * 7.3, a.oku('UVMap', 'FLOAT_VECTOR').x + k.Ton * 3.1)))   # uc yuzlerin UV'si ayri: yoksa alani sifir
        g = a.malzeme(a.renk(g, k.Ton), a['Ahşap']); g = a.uyari(L / n < bos + .05, 'Bu uzunluk için tahta çok fazla: üst üste biner ya da incecik kalır', g)
    halatlar = []
    dilim = [((1 + .15 * math.cos(3 * i * math.tau / 12)) * math.cos(i * math.tau / 12), (1 + .15 * math.cos(3 * i * math.tau / 12)) * math.sin(i * math.tau / 12)) for i in range(12)]
    uc_kol = a.profil(dilim)
    def halat(yol, yc, sayi):                                                            # uc kollu burgulu halat, uclari kapali
        c = a.n('SetCurveNormal', {'Curve': a.n('ResampleCurve', {'Curve': yol, 'Mode': 'Count', 'Count': sayi}), 'Mode': 'Z Up'})
        L_ = a.n('AttributeStatistic', {'Geometry': c, 'Attribute': a.n('SplineParameter')['Length']}, data_type='FLOAT', domain='POINT')['Max']
        c = a.n('SetCurveTilt', {'Curve': c, 'Tilt': a.n('SplineParameter')['Factor'] * a.m('ROUND', L_ / (yc * 24.)) * math.tau})   # tam tur: kapak govdeye oturur
        return govde(a, c, uc_kol, .25, tur=1., olcek=yc)                                # tur: cevrede tek doku tekrari (UV olceksiz kesitten)
    sayi = a.en_az(a.en_cok(a.m('CEIL', L / .06), 40.), 700.)
    with a.bolum('Uzun halatlar'):
        for i, s in enumerate((1., -1.)):
            dz = tek(20 + i) * U * .05
            el = a.n('SetPosition', {'Geometry': orta, 'Offset': a.xyz(0, (w * .5 + .12) * s, boy + dz * a.m('SINE', a.n('SplineParameter')['Factor'] * math.pi))})
            alt = a.n('SetPosition', {'Geometry': orta, 'Offset': a.xyz(0, (w * .5 - .1) * s, (tk + rr) * -1.)})
            halatlar += [halat(el, rr, sayi), halat(alt, rr * 1.15, sayi)]
    with a.bolum('Askılar'):
        adet = a.en_cok(a.m('ROUND', n / a['Askı aralığı']), 1.)
        nk = a.n('ResampleCurve', {'Curve': orta, 'Mode': 'Count', 'Count': adet + 1}); idx = a.sira
        nk, h = a.yakala(nk, 'POINT', M=('VECTOR', a.konum), F=('FLOAT', a.n('SplineParameter')['Factor']), Ic=('BOOLEAN', (idx > 0) & (idx < adet)))
        birim = a.n('ResampleCurve', {'Curve': a.n('CurvePrimitiveLine', {'Start': (0, 0, 0), 'End': (0, 0, 1)}), 'Mode': 'Count', 'Count': 5})
        daire = a.n('CurveArc', {'Resolution': 8, 'Radius': 1., 'Sweep Angle': math.tau}, mode='RADIUS')['Curve']
        ask, hq = a.yakala(govde(a, birim, daire, 1., tur=1.), 'POINT', Q=('VECTOR', a.konum))
        for i, s in enumerate((1., -1.)):
            m = a.gercek(a.ornekle(nk, ask, Selection=h.Ic)); v = hq.Q.z; z0 = (tk + rr) * -1.; z1 = boy + tek(20 + i) * U * .05 * a.m('SINE', h.F * math.pi)
            m = a.n('SetPosition', {'Geometry': m, 'Position': h.M + a.xyz(hq.Q.x * rr * .55, (w * .5 - .1 + v * .22) * s + hq.Q.y * rr * .55, z0 + (z1 - z0) * v)}); halatlar.append(m)
    with a.bolum('Direkler ve gergiler'):
        yuvar = a.n('CurveArc', {'Resolution': 11, 'Radius': 1., 'Sweep Angle': math.tau}, mode='RADIUS')['Curve']; direkler = []
        for e, ex in enumerate((-1., 1.)):
            for i, s in enumerate((1., -1.)):
                j = e * 2 + i; yy = (w * .5 + .12) * s; xx = L * (.5 * ex)
                dk = a.n('ResampleCurve', {'Curve': a.n('CurvePrimitiveLine', {'Start': a.xyz(xx, yy, -.8), 'End': a.xyz(xx, yy, boy + .2)}), 'Mode': 'Count', 'Count': 7})
                alt = 1. - a.n('SplineParameter')['Factor']                               # ust sabit (halat oraya baglanir), dip yamuk
                dk = a.n('SetPosition', {'Geometry': dk, 'Offset': a.xyz(tek(30 + j), tek(40 + j), 0) * (alt * U * .07)})
                pm = govde(a, dk, yuvar, 1., tur=1., olcek=.105)
                direkler.append(a.n('SetPosition', {'Geometry': pm, 'Offset': a.xyz(a.gurultu(a.konum, 5., 2.), a.gurultu(a.konum + (7, 0, 0), 5., 2.), 0) * (U * .025)}))
                sar = a.n('ResampleCurve', {'Curve': a.n('CurvePrimitiveLine', {'Start': (0, 0, -.09), 'End': (0, 0, .09)}), 'Mode': 'Count', 'Count': 81})
                aci = a.n('SplineParameter')['Factor'] * (math.tau * 4.5); sar = a.n('SetPosition', {'Geometry': sar, 'Offset': a.xyz(a.m('COSINE', aci) * .125, a.m('SINE', aci) * .125, 0)})
                halatlar.append(halat(a.n('Transform', {'Geometry': sar, 'Translation': a.xyz(xx, yy, boy)}), rr * .7, 90))
                halatlar.append(halat(a.n('CurvePrimitiveLine', {'Start': a.xyz(xx, yy, boy), 'End': a.xyz(xx + ex * 1.5, yy + s * .3, -.15)}), rr, 34))
                kazik = a.n('CurvePrimitiveLine', {'Start': a.xyz(xx + ex * 1.55, yy + s * .31, -.45), 'End': a.xyz(xx + ex * 1.45, yy + s * .29, .05)})
                direkler.append(govde(a, kazik, yuvar, 1., tur=1., olcek=.06))
        dg = a.malzeme(a.renk(a.birlestir(*direkler), .35), a['Ahşap'])
    with a.bolum('Çıkış'):
        hg = a.malzeme(a.renk(a.birlestir(*halatlar), .5), a['Halat']); g = a.yumusak(a.birlestir(g, dg, hg), math.radians(38))
    return a.bitir(g)

if __name__ == '__main__':
    from cek import Sahne, mat_col
    from disari import hazirla, denetim, ozet, fbx_yaz, geri_oku
    arg = sys.argv[sys.argv.index('--') + 1:]; K = os.path.abspath(arg[0]); os.makedirs(K, exist_ok=True)
    temiz()
    if 'en' in arg[1:]: dil('en')
    def malzeme(ad, koyu, acik):                                                         # kose rengiyle ton; FBX'e duz taban renk gider
        m = mat_col(ad, koyu, R=acik, puruz=.85); next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (*[(p + q) / 2 for p, q in zip(koyu, acik)], 1); return m
    ob = uret(kopru_agaci(), 'Kopru', Ahşap=malzeme('M_Ahsap', (.09, .045, .02), (.36, .21, .09)), Halat=malzeme('M_Halat', (.24, .16, .07), (.55, .40, .20)))
    print(olc(ob)); print('girdiler:', list(girdiler(ob.modifiers[0].node_group)))
    Sahne(960, 540).cek(os.path.join(K, 'kopru.png'), [ob], yon=(-.55, -1, .45))
    kaydet(os.path.join(K, 'kopru.blend'))
    s = hazirla(pisir(ob, 'SM_Kopru')); print(denetim(s, kapali=True))
    once = {s.name: ozet(s)}; yol = fbx_yaz([s], os.path.join(K, 'SM_Kopru.fbx')); print(geri_oku(yol, once))
