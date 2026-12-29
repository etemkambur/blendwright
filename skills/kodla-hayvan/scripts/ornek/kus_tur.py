# -*- coding: utf-8 -*-
"""Tombul kus (kus.py'deki onayli form): olculer, ayri parcalar, renkler. H = 1 birim, S metre."""
from form import *
from kabuk import Kabuk, egri_kabuk, aynala, yumusak
S = .16; AD = 'Kus'; ORTA = (0, .08, .68)
SIRT, GOG, KAR, KAN, GAG, BAC, KOY, ORT, KAP, KAP2 = [np.array(c) for c in ((.10, .17, .25), (.80, .19, .035), (.78, .70, .56), (.055, .085, .13), (.035, .03, .035), (.24, .11, .05), (.06, .10, .16), (.16, .25, .34), (.075, .125, .185), (.60, .15, .03))]
GOZ = dict(c=(.172, -.345, 1.03), R=.072, bak=(.66, -.75, .05), ust=.86, alt=.80, gen=1.0, egim=3)
KAPAK = dict(ust=(64, 98, 1.065), alt=(-58, 60, 1.04), don=(82, 44), uz=(1.12, 1.14))
ss = lambda x, a, b: sm(x, a, b)
mix = lambda c, d, w: c * (1 - np.asarray(w)[:, None]) + np.asarray(d) * np.asarray(w)[:, None]
# ---- govde: kanatsiz, gagasiz, kuyruksuz, bacaksiz puruzsuz yumurta
def govde_alan(dx):
    A = Alan((.46, -.62, .72, 1.36), dx); A.ekle(yumru((0, -.10, .63), (.365, .385, .365), (12, 0, 0)), 0); A.ekle(et([(0, .02, .60), (0, .20, .575), (0, .36, .555), (0, .52, .54)], [.345, .325, .22, .09], [.335, .305, .20, .07], n=30), .12)
    A.ekle(yumru((0, -.17, .985), (.300, .290, .265)), .12); A.ekle(yumru((.15, -.30, .90), (.12, .12, .10)), .08); A.ekle(yumru((.135, .03, .335), (.095, .11, .11)), .07)      # son: but kabartisi (uyluk kemigi onu oynatir)
    goz_yeri(A, GOZ['c'], GOZ['R'], GOZ['bak'], ust=GOZ['ust'], alt=GOZ['alt'], gen=GOZ['gen'], egim=GOZ['egim'], et_=1.13, k=.035); return A
def govde_renk(P, H):
    X, Y, Z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; C = np.tile(SIRT, (len(P), 1)); dis = np.sqrt((X / .335) ** 2 + ((Z - .80) / .36) ** 2); on = ss(-Y, .02, .16)
    C = mix(C, KAR, ss(-Z, -.52, -.40) * (Y < .6)); C = mix(C, GOG, (1 - ss(dis, .86, .98)) * on); a = np.sqrt((X / .085) ** 2 + ((Z - .925) / .035) ** 2); C = mix(C, (.05, .012, .01), (1 - ss(a, .55, .9)) * (Y < -.38)); return C * (1 + .10 * np.clip(H / max(H.max(), 1e-6), 0, 1))[:, None]
# ---- kanat: govdenin disindaki kilavuz yuzey ustunde (a: omuzdan uca, r: arka kenara, c: disa)
KIS, ICE = .52, .08; OMZ, EG = (-.20, .72), np.radians(12); KM, KR = V3(0, .05, .62), V3(.384, .64, .52)
def kilavuz(y, z):
    q = np.clip(1 - ((y - KM[1]) / KR[1]) ** 2 - ((z - KM[2]) / KR[2]) ** 2, .02, 1); x = KR[0] * np.sqrt(q); return x * (1 - ICE * sm(y, 0, .24)) * (1 - KIS * sm(y, .10, .72))            # arkada govde daraliyor, kanat da ona yaslansin
def kanat_yer(a, r, c):
    a, r, c = np.broadcast_arrays(np.asarray(a, float), r, c); y = OMZ[0] + a * np.cos(EG) + r * np.sin(EG); z = OMZ[1] - a * np.sin(EG) + r * np.cos(EG); x = kilavuz(y, z); e = 1e-3; n = bir(np.stack([np.ones_like(x), -(kilavuz(y + e, z) - kilavuz(y - e, z)) / (2 * e), -(kilavuz(y, z + e) - kilavuz(y, z - e)) / (2 * e)], -1)); return np.stack([x, y, z], -1) + n * c[..., None]
def kanat_nor(a, r): return bir(kanat_yer(a, r, .01) - kanat_yer(a, r, 0.))
YAP = ((-.115, -.095, -.04, .06, .20, .34, .44, .52, .555), (0, .055, .110, .148, .155, .128, .090, .045, 0))   # yaprak: boy, yari en
# tuyler: ad, kok a, kok r, kapali aci, acik aci (derece, uca gore arkaya), boy, yari en
TUY = [('Feather1', .400, -.055, -7, 4, .40, .050), ('Feather2', .375, -.030, -1, 17, .43, .054), ('Feather3', .335, -.005, 4, 31, .41, .056), ('Feather4', .285, .015, 9, 45, .37, .056), ('Feather5', .220, .030, 14, 60, .34, .056), ('Feather6', .150, .040, 20, 75, .31, .056), ('Feather7', .080, .045, 26, 90, .28, .054)]
KAT = lambda i: .012 + .0080 * i                                                  # tuyun govdeden katman yuksekligi
def yaprak():
    a0, a1 = YAP[0][0], YAP[0][-1]
    def yer(t, f, ek=0.): a = a0 + (a1 - a0) * (t - .06 * np.sin(2 * np.pi * t)); w = np.maximum(yumusak(a, *YAP), 1e-4); h = .046 * np.clip(w / .13, 0, 1) ** .6; z = np.sin(f); return kanat_yer(a, w * np.cos(f), .052 - .070 * (1 - sm(a, -.115, .10)) + (h + ek) * np.sign(z) * np.abs(z) ** .85)
    def pul(t, f):                                                               # ortu tuyleri: uc sira pul, yalniz dis yuz
        a = a0 + (a1 - a0) * (t - .06 * np.sin(2 * np.pi * t)); r = yumusak(a, *YAP) * np.cos(f); return a, r
    def deger(t, f):
        a, r = pul(t, f); H = np.zeros(len(a)); dis = np.sin(f) > .05
        for i, (k, u) in ((2, (.42, .17)), (1, (.29, .17)), (0, (.16, .17))):                # sira: a = k civarinda biten puller
            for j in range(5): m = -.12 + .06 * j + .03 * (i % 2); s = (a - (k - u - .35 * abs(m + .02))) / u; w_ = .037 * np.sqrt(np.clip(1 - np.clip((s - .45) / .55, 0, 1) ** 2, 0, 1)); q = (r - m) / np.maximum(w_, 1e-4); ic = (s > 0) & (s < 1) & (np.abs(q) < 1); H = np.where(ic, .25 + .75 * s, H)
        return H * dis
    kab = lambda t, f: .007 * deger(t, f)
    def renk(t, f, P): h = deger(t, f); a, r = pul(t, f); C = np.tile(KOY, (len(P), 1)); C = mix(C, ORT, sm(h, .5, 1) * .85 * sm(a, .05, .2)); return mix(C, KAN * 1.4, (np.sin(f) < 0) * .6)
    return Kabuk('Yaprak.L', yer, 11, 10, renk, kab, (150, 160), .12)
def tuy_en(t, w): return w * yumusak(t, (0, .10, .35, .65, .86, .96, 1), (.02, .62, .95, 1, .72, .34, .02))
def tuy_kabarti(t, f): u = np.abs(np.cos(f)); return .0035 * np.exp(-(u / .10) ** 2) + .0012 * np.sin(38 * t + 9 * u) * sm(u, .12, .3) * (1 - sm(u, .85, 1))
def tuy(i):
    ad, a, r, k, ac, L, w = TUY[i]; b = np.radians(k); e, y = V3(np.cos(b), np.sin(b), 0), V3(-np.sin(b), np.cos(b), 0)
    def yer(t, f, ek=0.): p = L * t; q = tuy_en(t, w) * np.cos(f); return kanat_yer(a + e[0] * p + y[0] * q, r + e[1] * p + y[1] * q, KAT(i) + (.0085 * np.clip(tuy_en(t, w) / w, .05, 1) + ek) * np.sin(f))
    def renk(t, f, P): C = np.tile(KAN * (1.15 + .06 * i), (len(P), 1)); C = mix(C, ORT, sm(np.abs(np.cos(f)), .80, 1) * .75 * sm(t, .1, .3)); return mix(C, KAN * .6, sm(t, .86, 1) * .6)
    return Kabuk(ad + '.L', yer, 5, 4, renk, tuy_kabarti, (90, 64), .75)
# ---- gaga, tepe, kuyruk, bacak
sivri = lambda w, us=.55: (lambda t: w * np.clip(1 - t, 0, 1) ** us * np.clip(t / .08, 0.02, 1) ** .5)
duz = lambda c: (lambda t, f, P: np.tile(c, (len(P), 1)))
KUY = [('Tail', 0, 0.), ('TailA.L', 13, .010), ('TailB.L', 27, .020)]
def kuyruk(i):
    ad, ac, al = KUY[i]; c, s = np.sin(np.radians(ac)), np.cos(np.radians(ac)); K = [(.05 * c, .40, .568 - al), (.235 * c, .40 + .22 * s, .548 - al), (.42 * c, .40 + .44 * s, .505 - al)]; renk = lambda t, f, P: mix(mix(np.tile(KAN * 1.25, (len(P), 1)), ORT, sm(np.abs(np.cos(f)), .8, 1) * .7), KAN * .6, sm(t, .86, 1) * .6)
    return Kabuk(ad, egri_kabuk(K, lambda t: tuy_en(t, .062), lambda t: .009 * np.clip(tuy_en(t, 1), .05, 1), (s, -c, 0)), 5, 4, renk, tuy_kabarti, (90, 64), .75)
GAGA_MEN = (0, -.375, .905)                                                      # alt gaga mentesesi
X_ = .135; KALCA, TOPUK, AYAK, PARMAK = V3(X_, .00, .40), V3(X_, .062, .165), V3(X_, .025, .040), V3(X_, -.13, .025)
def parcalar():
    L = [Kabuk('GagaUst', egri_kabuk([(0, -.36, .965), (0, -.45, .966), (0, -.55, .945), (0, -.635, .895)], sivri(.092), sivri(.052), (1, 0, 0)), 7, 8, lambda t, f, P: mix(np.tile(GAG, (len(P), 1)), GAG * 2.2, sm(t, .5, 1) * .5), None, (64, 64), .55),
         Kabuk('GagaAlt', egri_kabuk([(0, -.36, .912), (0, -.45, .908), (0, -.52, .900), (0, -.585, .886)], sivri(.074), sivri(.028), (1, 0, 0)), 5, 7, duz(GAG), None, (64, 64), .55)]
    tp = lambda w: (lambda t: w * yumusak(t, (0, .15, .4, .7, .9, 1), (.3, .9, 1, .58, .20, .01)))
    for ad, K, w in (('Tepe1', [(0, -.20, 1.19), (0, -.15, 1.29), (0, -.02, 1.375)], .058), ('Tepe2.L', [(.03, -.16, 1.19), (.045, -.07, 1.265), (.06, .045, 1.295)], .046)): L.append(Kabuk(ad, egri_kabuk(K, tp(w), tp(w * .6), (1, 0, 0)), 5, 4, duz(SIRT * 1.05), None, (64, 48), .4))
    L += [kuyruk(i) for i in range(3)]; L.append(yaprak()); L += [tuy(i) for i in range(7)]
    bk = lambda t: yumusak(t, (0, .06, .3, .55, .62, .9, 1), (.004, .032, .034, .027, .030, .026, .004)); R_ = lambda t, f, P: mix(np.tile(BAC, (len(P), 1)), BAC * .55, sm(np.cos(P[:, 2] * 260), .55, .95) * .5 * (P[:, 2] > .05))
    L.append(Kabuk('Bacak.L', egri_kabuk([(X_, .035, .30), tuple(TOPUK + [0, -.004, .03]), tuple(TOPUK + [0, -.004, -.03]), tuple(AYAK - [0, 0, .012])], bk, bk, (1, 0, 0)), 6, 4, R_, None, (90, 32)))
    for i, (ac, l) in enumerate(((-24, .15), (2, .175), (28, .15), (180, .125))): r = np.radians(ac); d = V3(np.sin(r), -np.cos(r), 0); pr = lambda t: yumusak(t, (0, .1, .5, .8, 1), (.004, .026, .023, .019, .003)); L.append(Kabuk('Parmak%d.L' % (i + 1), egri_kabuk([tuple(AYAK * [1, 1, 0] + d * -.015 + [0, 0, .026]), tuple(AYAK * [1, 1, 0] + d * .55 * l + [0, 0, .0235]), tuple(AYAK * [1, 1, 0] + d * l + [0, 0, .006])], pr, pr, tuple(np.cross(d, (0, 0, 1)))), 3, 3, lambda t, f, P: mix(np.tile(BAC, (len(P), 1)), GAG * 1.5, sm(t, .80, .88)), None, (48, 32)))
    return [x for k in L for x in ((k, aynala(k)) if k.ad.endswith('.L') else (k,))]
