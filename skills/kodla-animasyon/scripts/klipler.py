# -*- coding: utf-8 -*-
"""Denenmis tablolar (30 fps, 1,7 m insan). Her islev bir Tablo dondurur. Yeni klip: en yakinini kopyala, sayilari degistir, seride bak."""
import copy, numpy as np
from anim import Tablo, LIN, SERT, gogse, el, dunya_ayak, dunya_el, yere_koy, yatir, yatik

def yuruyus(hiz=1.3, N=30):
    """Kare 0: sol topuk temasi, 15: sag. hiz = 2 * adim / sure. Ayak yerde sabit hizla geri gider."""
    T = Tablo(N, True); T.hiz = hiz; v = hiz / T.fps; b = 17.; T.basan['L'] = [(0, b)]
    T.koy('kz', {0: -.037, 3.5: -.047, 8.5: -.018}, 1).koy('kx', {7: .022}, -1).koy('kyaw', {1: -8}, -1).koy('kyat', {5.5: -4}, -1).koy('kegim', 3)
    T.koy('gyaw', {2.5: 7}, -1).koy('gyat', {6.5: 2}, -1).koy('gegim', {0: 4, 3.5: 5.5, 8: 3.5, 11.5: 3}, 1, gec=1)
    T.koy('ay', {0: (.255, LIN), b: .255 - v * b, 23.5: -.10, 28: .28}).koy('az', {0: 0, b: 0, 20: .035, 23.5: .05, 27: .03}).koy('ax', {0: (-.045, LIN), b: -.045, 23.5: -.032}).koy('ayaw', 4)
    T.koy('aeg', {0: 18, 3: 0, 7.5: 0, 11: -9, 14: -23, b: -50, 19: -57, 22.5: -38, 25.5: 0, 28: 17}).koy('parmak', {0: 1, b: 1, 20.5: .35, 27: 1})
    T.koy('kol', {3: -22, 18: 18}).koy('dirsek', {4: 13, 20: 33}).koy('yan', {3: 14, 10: 11, 18: 13, 26: 10}).koy('ic', {3: 5, 18: 25}).koy('bilek', {10: 8, 25: -4}).koy('omuz', {2: -4, 17: 4}).koy('yumruk', .3)
    return T

def kosu(hiz=3.6, N=20):
    """Kare 0: sol temas, 5.5: kopus, 5.5-10: iki ayak havada."""
    T = Tablo(N, True); T.hiz = hiz; v = hiz / T.fps; b = 5.3; T.basan['L'] = [(0, b)]
    T.koy('kz', {0: -.045, 2.5: -.072, 6: -.026, 8: -.006}, 1).koy('kx', {2.5: .012}, -1).koy('kyaw', {5.5: 9}, -1).koy('kyat', {2.5: -5}, -1).koy('kegim', 8)
    T.koy('gyaw', {6.5: -14}, -1).koy('gyat', {3: 4}, -1).koy('gegim', {1: 12, 5: 15, 8.5: 11}, 1).koy('begim', 3)
    T.koy('ay', {0: (.205, LIN), b: .205 - v * b, 7.3: -.52, 10: -.37, 13: 0, 16: .235, 17.8: .255}).koy('az', {0: 0, b: 0, 8: .13, 11: .29, 13.5: .25, 16: .15, 18.5: .035}).koy('ax', {0: (-.085, LIN), b: -.085, 12: -.06}).koy('ayaw', 2)
    T.koy('aeg', {0: 6, 1: 0, 2.5: 0, b: -50, 8: -75, 11: -78, 14: -45, 17: 0, 19: 6}).koy('parmak', {0: 1, b: 1, 8: .2, 17: .5})
    T.koy('kol', {6.5: 38, 16.5: -48}).koy('dirsek', {2: 75, 7: 100, 12: 75, 17: 86}).koy('yan', {6.5: 14, 16.5: 22}).koy('ic', {6.5: 35, 16.5: 5}).koy('omuz', {5.5: 8, 15.5: -8}).koy('yumruk', .7)
    return T

def bekleme(N=120):
    """Agirlik sag bacakta, sol ayak onde ve disa donuk. Bir nefes = bir tur."""
    T = Tablo(N, True); y = N / 2; T.basan = {'L': [(0, N)], 'R': [(0, N)]}
    T.koy('kz', {0: -.027, y: -.014}).koy('kx', {10: -.040, y + 10: -.018}).koy('ky', {30: .004, y + 30: -.004}).koy('kyaw', -4).koy('kyat', {10: 4.5, y + 10: 2.5}).koy('kegim', 1)
    T.koy('gyaw', {20: 4, y + 20: 2}).koy('gyat', {14: -2.5, y + 14: -1.5}).koy('gegim', {0: 4.5, y: -.5}, gec=3).koy('begim', {0: 1, y: 2}, gec=8).koy('byaw', {25: 5, y + 35: -4})
    T.koy('ay', .06, yan='L').koy('ax', .015, yan='L').koy('ayaw', 14, yan='L').koy('diz', 8, yan='L').koy('ay', -.03, yan='R').koy('ax', .0, yan='R').koy('ayaw', 5, yan='R')
    for q, k, g in (('L', 1, 6), ('R', -1, 9)): T.koy('omuz_z', {0: -2, y: 4}, yan=q, gec=4).koy('kol', {0: 2, y: -1}, yan=q, gec=g, ek=2 * k).koy('yan', {0: 11, y: 13}, yan=q, gec=g).koy('dirsek', {0: 14, y: 21}, yan=q, gec=g + 3, ek=3 * k).koy('ic', 22, yan=q).koy('bilek', {0: 3, y: 7}, yan=q, gec=g + 6).koy('yumruk', .33 + .03 * k, yan=q)
    return T

def ziplama(yuk=.40):
    """Tek parca: 0-9 hazirlik, 14 kopus, 31 inis (sag ayak 1 kare gec), 36 dip, 54 durus. yuk: kokun yukselmesi (m); havadaki sure bundan cikar (kok_z serbest dusme)."""
    g = 9.81; fps = 30; hava = 2 * (2 * yuk / g) ** .5 * fps; k0 = 14.; k1 = k0 + hava; v = g * hava / fps / 2 / fps; N = int(round(k1)) + 23; T = Tablo(N); T.basan = {'L': [(0, k0), (k1, N)], 'R': [(0, k0), (k1 + 1, N)]}; T.olay = {'kopus': k0, 'inis': k1}; a = k1
    T.koy('kok_z', {0: 0, k0: (0, (0, v)), **{k0 + hava * i / 6: (yuk * (1 - (i / 3 - 1) ** 2), (v * (1 - i / 3), v * (1 - i / 3))) for i in range(1, 6)}, k1: (0, (-v, 0)), N: 0})
    T.koy('kz', {0: -.012, 2: -.006, 7: -.29, 9.5: -.33, k0: (.078, (v, 0)), k0 + 4: .06, k0 + 9: .015, a: (.01, (0, -v)), a + 3.5: -.235, a + 5.5: -.265, a + 20: -.012}).koy('ky', {0: 0, 9: -.10, k0: .02, a: -.02, a + 5: -.09, a + 20: 0})
    T.koy('kegim', {0: 1, 8: 30, 10: 32, k0: -2, a - 5: 8, a: 10, a + 5: 28, a + 20: 1}).koy('gegim', {0: 2, 9: 42, 10.5: 44, k0 + 1: -4, a - 5: 8, a: 14, a + 6: 40, a + 21: 2}).koy('begim', {0: 0, 9: 12, k0 + 1: -8, a - 4: 12, a + 5: 10, a + 21: 0})
    for q, d in (('L', 0), ('R', 1.)):
        T.koy('aeg', {0: 0, 9: 0, 11: -14, k0: -55, k0 + 3: -58, a - 6: -25, a - 2: -24, a + d: -20, a + d + 2: 0}, yan=q).koy('az', {0: 0, k0: 0, k0 + 4: .02 + .02 * d, k0 + 9: .07 + .09 * d, a - 3: .035, a + d: 0}, yan=q).koy('parmak', {0: 1, k0: 1, k0 + 4: .2, a - 3: .5, a: 1}, yan=q)
        T.koy('ay', {0: .03 - .06 * d, k0: .03 - .06 * d, k0 + 8: .10 - .02 * d, a + d - .5: .05 - .07 * d}, yan=q).koy('ax', {0: 0, k0: 0, a + d - 1: .03}, yan=q).koy('diz', {0: 2, 9: 12, k0: 2, a: 4, a + 5: 14, a + 20: 2}, yan=q).koy('ayaw', 6, yan=q)
        T.koy('kol', {0: 0, 6: -55, 8: -58, k0: 92, k0 + 4: 135, a - 5: 88, a: 58, a + 5: 8, a + 9: -14, a + 21: 0}, yan=q, gec=.25 * d, kat=1 - .08 * d).koy('dirsek', {0: 18, 9: 14, 12: 48, k0 + 3: 22, a: 45, a + 6: 30, a + 21: 18}, yan=q, gec=.35 * d).koy('yan', {0: 12, 9: 18, k0 + 3: 20, a: 40, a + 6: 26, a + 21: 12}, yan=q).koy('ic', {0: 15, k0 + 3: 5, a: 0, a + 21: 15}, yan=q).koy('omuz_z', {0: 0, 9: -3, k0 + 2: 18, a: 6, a + 5: -3, a + 20: 0}, yan=q).koy('yumruk', {0: .25, 9: .5, k0 + 4: .15, a: .15, a + 21: .25}, yan=q)
    return T

def yumruk(R, dirsek=25, disa=0.15, ileri=0.28):
    """Sag duz yumruk, guard'dan guard'a, 40 kare. dirsek, disa, ileri: guard'da arka dirsegin yonu ve elin yeri; dirsek kaburgaya girmesin. 9 beklenti, 10 mikro beklenti, 14 VURUS (4 kare), 14-20 tutma (geri tepme), 38 durus. Sira: arka ayak, kalca (1 kare once), gogus, el."""
    T = Tablo(40); T.basan = {'L': [(0, 40)], 'R': [(0, 40)]}; T.olay = {'vurus': 14}; V = 14
    T.koy('kz', {0: -.095, 2: -.09, 9: -.13, V: (-.125, SERT), 19: -.135, 38: -.095}).koy('ky', {0: 0, 2: .01, 8.5: -.07, 9.5: -.075, V - 1: (.13, SERT), 16: .115, 20: .11, 37: 0}).koy('kx', {0: 0, 9: -.03, V: .03, 19: .03, 37: 0})
    T.koy('kyaw', {0: -35, 2: -33, 8: -50, 9.5: -53, V - 1: (18, SERT), 16: 22, 20: 20, 36: -35}).koy('gyaw', {0: -38, 2: -35, 9: -60, 10: -64, V: (46, SERT), 16: 50, 20: 46, 37: -38}).koy('kegim', {0: 6, 9: 2, V: 10, 20: 9, 37: 6}).koy('gegim', {0: 10, 9: 4, 10: 3, V: 18, 20: 15, 38: 10}).koy('gyat', {0: 0, 10: -7, V: 5, 20: 4, 38: 0})
    T.koy('begim', 4).koy('byaw', {0: 0, 10: -8, V: 6, 38: 0})
    T.koy('ay', .17, yan='L').koy('ax', -.02, yan='L').koy('ayaw', -2, yan='L').koy('ay', -.26, yan='R').koy('ax', .02, yan='R').koy('ayaw', {0: 32, 9: 38, V: -14, 20: -14, 34: 32}, yan='R').koy('aeg', {0: -6, 9: 0, V: -38, 20: -36, 35: -6}, yan='R').koy('diz', {0: 4, V: 0, 38: 4})
    T.koy('el', 1).koy('dunya', 1).koy('yumruk', 1).koy('bur', 5).koy('omuz', {0: 6, 10: -8, V: 20, 19: 17, 38: 6}, yan='R').koy('omuz_z', {0: 3, V: 6, 38: 3}, yan='R')
    sol = {0: (.09, .43, 1.41), 10: (.08, .40, 1.42), V: (.22, .42, 1.42), 20: (.22, .41, 1.41), 38: (.09, .43, 1.41)}; vur, tut = R.uzan(T, V, 'R', (.03, 1.1, 1.40)), R.uzan(T, 20, 'R', (.03, 1.1, 1.39), .93); ara = R.uzan(T, V - 1, 'R', (.03, 1.1, 1.40), .76)          # ara: son karede dirsek 80'den 30'a acilir; yoksa butun acilma tek kareye kalir
    G = (disa, ileri, 1.41); sag = {0: G, 9: (disa + .08, ileri - .21, 1.34), 10: (disa + .085, ileri - .225, 1.335), V - 1: ara, V: vur, 16: tuple(a + (b - a) * .7 for a, b in zip(vur, tut)), 20: tut, 29: (disa - .02, ileri + .15, 1.41), 38: G}
    for i, a in enumerate(('ex', 'ey', 'ez')): T.koy(a, {t: p[i] for t, p in sol.items()}, yan='L').koy(a, {t: (p[i], SERT) if t == V else p[i] for t, p in sag.items()}, yan='R')
    T.koy('dyon', 12, yan='L').koy('dyon', {0: dirsek, 10: dirsek + 8, V - 1: dirsek + 6, V: 58, 20: 55, 38: dirsek}, yan='R')
    return T

def ziplama_oyun(R, yuk=.40):
    """Oyun icin uc yerinde klip: Jump_Start, Jump_Air_Loop, Jump_Land. Ek yerlerinde poz birebir ayni; yuksekligi oyun kodu verir. {ad: (action, Tablo)}"""
    T = ziplama(yuk); h = int(T.olay['inis']) - 4; H = T.dondur(h, 24); p = T.kare(h)
    for q, i in (('L', 0), ('R', 1)):
        for a, g in (('az', .012), ('aeg', 4), ('kol', 5), ('yan', 4), ('dirsek', 4)): v = p[a + '.' + q]; H.koy(a, {0: v, 9 + 3 * i: v + g}, yan=q)
    H.koy('gegim', {0: p['gegim'], 12: p['gegim'] + 2})
    B, I = copy.copy(T), copy.copy(T); B.olay = {'kopus': T.olay['kopus']}; I.olay = {'inis': T.olay['inis'] - h}
    return {'Jump_Start': (R.pisir('Jump_Start', T, aralik=(0, h)), B), 'Jump_Air_Loop': (R.pisir('Jump_Air_Loop', H), H), 'Jump_Land': (R.pisir('Jump_Land', T, aralik=(h, T.N)), I)}

def comel(R, hiz=.9, N=32):
    """0: sol topuk, 16: sag. Basma 20 kare (cift basma 2 x 4)."""
    T = Tablo(N, True); T.hiz = hiz; v = hiz / T.fps; b = 20.; a0 = .27; T.basan['L'] = [(0, b)]
    T.koy('kz', {0: -.262, 4: -.280, 10.5: -.245}, 1).koy('kx', {8: .028}, -1).koy('kyaw', {1: -9}, -1).koy('kyat', {6: -3}, -1).koy('kegim', {0: 16, 5: 18, 11: 15}, 1)
    T.koy('gyaw', {3: 8}, -1).koy('gyat', {7: 2.5}, -1).koy('gegim', {0: 27, 4: 29, 11: 26}, 1, gec=1).koy('begim', 8)
    T.koy('ay', {0: (a0, LIN), b: a0 - v * b, 26: -.03, 30: .29}).koy('az', {0: 0, b: 0, 23: .045, 26.5: .065, 30: .02}).koy('ax', {0: (.015, LIN), b: .015, 26: .0}).koy('ayaw', 9).koy('diz', 7)
    T.koy('aeg', {0: 9, 3: 0, 11: 0, 15: -10, b: -40, 22: -45, 25.5: -20, 28: 2, 30: 9}).koy('parmak', {0: 1, b: 1, 23: .35, 29: 1})
    T.koy('el', 1); p = T.kare(8)
    for q, h, f in (('L', (.14, .57, 1.07), 0), ('R', (.18, .45, 1.00), N / 2)):
        g = gogse(R, p, q, h); el(T, q, {(5 + f) % N: g + (0, -.030, -.016), (21 + f) % N: g + (.010, .030, .012)}); T.koy('dyon', 28, yan=q).koy('bilek', {(9 + f) % N: 4, (25 + f) % N: -4}, yan=q).koy('yumruk', .45 if q == 'L' else .55, yan=q).koy('bur', 10, yan=q)
    return T

def guard(R, N):
    """Ortak guard durusu: butun dovus klipleri buradan baslar ve burada biter, boylece birbirine baglanir. (Tablo, poz, el yerleri). Yumrugun 0. karesi; eller gogus uzayinda (govde sarsilinca eller de gitsin)."""
    p = yumruk(R).kare(0); T = Tablo(N); g = {q: gogse(R, p, q, [p[a + '.' + q] for a in ('ex', 'ey', 'ez')]) for q in 'LR'}
    for a, v in p.items():
        if a.startswith('kok') or a.split('.')[0] in ('ex', 'ey', 'ez') + ('dunya',): continue
        T.koy(a.split('.')[0], v, yan=a[-1] if '.' in a else None)
    T.koy('dunya', 0)
    for q in 'LR': el(T, q, {0: g[q]})
    return T, p, g

def darbe(R, N=38):
    """0: temas (gogsun sagi, onden). 4: en geri. 4-10 sag ayak geri adim. 20-28 geri doner."""
    T, p, g = guard(R, N); T.olay = {'darbe': 0, 'adim': 10}; T.basan = {'L': [(0, N)], 'R': [(0, 4), (10, 21), (28, N)]}
    h = lambda a: p[a]
    T.koy('gyaw', {0: (h('gyaw'), (0, -13)), 4: -72, 5.5: -74, 14: -62, 30: h('gyaw')}).koy('kyaw', {0: h('kyaw'), 1: -36, 5.5: -49, 14: -45, 31: h('kyaw')}); G, K = yatik(p, 'g'), yatik(p, 'k')
    yatir(T, 'g', {0: (*G, (0, -11), (0, -1)), 4: (-23, -9), 5.5: (-25, -10), 14: (17, -4), 17: (19, -4), 33: G}); yatir(T, 'k', {0: K, 1: (K[0] - 1, K[1]), 6.5: (-9, -5), 14: (13, -4), 31: K})
    T.koy('ky', {0: 0, 1: -.02, 6: -.17, 11: -.225, 14: -.215, 20: -.08, 30: 0}).koy('kz', {0: h('kz'), 4: -.10, 11: -.175, 13.5: -.19, 21: -.12, 28: -.115, 35: h('kz')}).koy('kx', {0: 0, 6: -.01, 12: -.03, 20: .02, 32: 0})
    T.koy('begim', {0: 4, 2: 14, 7: -10, 16: 8, 32: 4}).koy('byaw', {0: 0, 2: 12, 8: -14, 20: 0})
    T.koy('ay', {0: -.26, 4: -.26, 10: -.52, 21: -.52, 28: -.26}, yan='R').koy('az', {0: 0, 4: 0, 7: .05, 10: 0, 21: 0, 24.5: .05, 28: 0}, yan='R').koy('aeg', {0: -6, 4: -16, 7: -20, 10: -24, 13: -10, 18: -16, 21: -36, 24.5: -26, 28: -12, 34: -6}, yan='R').koy('ayaw', {0: 32, 4: 32, 10: 38, 21: 38, 28: 32}, yan='R')
    T.koy('aeg', {0: 0, 7: 0, 11: 9, 14: 8, 19: 0}, yan='L')
    w = {q: np.array([p[a + '.' + q] for a in ('ex', 'ey', 'ez')]) for q in 'LR'}; dw = lambda q, t, k: gogse(R, T.kare(t), q, w[q] + k)
    el(T, 'R', {0: g['R'], 1: dw('R', 1, (.025, -.02, -.03)), 2: dw('R', 2, (.07, -.045, -.065)), 4: dw('R', 4, (.16, -.13, -.15)), 7: dw('R', 7, (.24, -.25, -.30)), 10: dw('R', 10, (.21, -.26, -.31)), 16: dw('R', 16, (.08, -.12, -.20)), 30: g['R']})
    el(T, 'L', {0: g['L'], 1: dw('L', 1, (.0, -.015, -.01)), 4: dw('L', 4, (.03, -.11, -.10)), 7: dw('L', 7, (.10, -.21, -.24)), 10: dw('L', 10, (.09, -.21, -.29)), 16: dw('L', 16, (.02, -.09, -.17)), 28: g['L']})
    T.koy('omuz', {0: 6, 3: -16, 6: -14, 16: 4, 28: 6}, yan='R').koy('omuz_z', {0: 3, 3: 10, 12: 2, 26: 3}, yan='R').koy('yumruk', {0: 1, 6: .5, 12: .55, 24: 1}).koy('dyon', {0: 25, 4: 58, 7: 72, 14: 50, 30: 25}, yan='R').koy('dyon', {0: 12, 8: 35, 27: 12}, yan='L')
    return T

def kacin(R, yol=1.2, N=36):
    """Sola kacinma. 3 yuklenme, 4 sol ayak kalkar, 8 sag ayak iter ve kopar, 12 sol basar, 16 sag basar, 17 dip, 34 guard."""
    T, p, g = guard(R, N); T.olay = {'kopus': 8, 'inis': 12}; T.basan = {'L': [(0, 4), (12, N)], 'R': [(0, 8), (16, N)]}; h = lambda a: p[a]; y = yol / 1.2
    T.koy('kok_x', {0: 0, 2: 0, 8: .40 * y, 12: .84 * y, 20: 1.17 * y, 25: yol, N: yol})
    a, b = p['ax.L'], -p['ax.R']; dunya_ayak(T, 'L', {0: a, 4: a, 12: a + yol}); dunya_ayak(T, 'R', {0: b, 8: b, 16: b + yol})
    T.koy('kx', {0: 0, 3: -.055, 8: .03, 13: -.01, 18: .05, 23: .03, 33: 0}).koy('kz', {0: h('kz'), 3.5: -.205, 8: -.145, 10: -.125, 12: -.16, 16: -.26, 18: -.275, 33: h('kz')}).koy('ky', {0: 0, 4: -.02, 12: 0, 18: -.03, 32: 0})
    T.koy('kyaw', {0: h('kyaw'), 8: -24, 13: -22, 18: -34, 28: h('kyaw')}).koy('gyaw', {0: h('gyaw'), 3: -42, 9: -24, 18: -40, 30: h('gyaw')}); G, K = yatik(p, 'g'), yatik(p, 'k')
    yatir(T, 'g', {0: G, 3: (20, -6), 8: (24, 27), 12: (24, 22), 17: (31, 18), 19: (31, 19), 33: G}); yatir(T, 'k', {0: K, 3.5: (10, 0), 9: (8, -4), 13: (8, -3), 18: (15, 5), 32: K})
    T.koy('az', {0: 0, 4: 0, 8: .09, 12: 0}, yan='L').koy('aeg', {0: 0, 4: -8, 7: -14, 12: -8, 14: 0}, yan='L').koy('az', {0: 0, 8: 0, 12: .10, 16: 0}, yan='R').koy('aeg', {0: -6, 3: -4, 8: -48, 11: -44, 16: -20, 19: -8, 30: -6}, yan='R').koy('diz', {0: 4, 9: 10, 18: 12, 32: 4})
    el(T, 'R', {0: g['R'], 5: g['R'] + (.0, .0, .04), 11: g['R'] + (.05, .0, .02), 19: g['R'] + (.0, -.01, .07), 32: g['R']}); el(T, 'L', {0: g['L'], 5: g['L'] + (.0, .0, .03), 11: g['L'] + (.05, .0, .01), 19: g['L'] + (.02, -.01, .07), 32: g['L']})
    return T

def kacin_sag(R, yol=1.2, N=36):
    """Saga kacinma. Aynasi degil: guardda sag ayak geridedir, once O kalkar. 3 yuklenme, 4 sag ayak kalkar, 8 sol ayak iter ve kopar, 12 sag basar, 16 sol basar, 18 dip, 33 guard."""
    T, p, g = guard(R, N); T.olay = {'kopus': 8, 'inis': 12}; T.basan = {'R': [(0, 4), (12, N)], 'L': [(0, 8), (16, N)]}; h = lambda a: p[a]; y = yol / 1.2
    T.koy('kok_x', {0: 0, 2: 0, 8: -.40 * y, 12: -.84 * y, 20: -1.17 * y, 25: -yol, N: -yol})
    a, b = p['ax.L'], -p['ax.R']; dunya_ayak(T, 'R', {0: b, 4: b, 12: b - yol}); dunya_ayak(T, 'L', {0: a, 8: a, 16: a - yol})
    T.koy('kx', {0: 0, 3: .055, 8: -.03, 13: .01, 18: -.05, 23: -.03, 33: 0}).koy('kz', {0: h('kz'), 3.5: -.205, 8: -.145, 10: -.125, 12: -.16, 16: -.26, 18: -.275, 33: h('kz')}).koy('ky', {0: 0, 4: -.02, 12: 0, 18: -.03, 32: 0})
    T.koy('kyaw', {0: h('kyaw'), 8: -44, 13: -45, 18: -34, 28: h('kyaw')}).koy('gyaw', {0: h('gyaw'), 3: -32, 9: -54, 18: -38, 30: h('gyaw')}); G, K = yatik(p, 'g'), yatik(p, 'k')
    yatir(T, 'g', {0: G, 3: (20, 6), 8: (24, -27), 12: (24, -22), 17: (31, -18), 19: (31, -19), 33: G}); yatir(T, 'k', {0: K, 3.5: (10, 0), 9: (8, 4), 13: (8, 3), 18: (15, -5), 32: K})
    T.koy('az', {0: 0, 4: 0, 8: .09, 12: 0}, yan='R').koy('aeg', {0: -6, 4: -12, 8: -24, 12: -14, 15: -6}, yan='R').koy('az', {0: 0, 8: 0, 12: .10, 16: 0}, yan='L').koy('aeg', {0: 0, 3: 0, 8: -44, 11: -40, 16: -16, 19: 0}, yan='L').koy('diz', {0: 4, 9: 10, 18: 12, 32: 4})
    el(T, 'R', {0: g['R'], 5: g['R'] + (.0, .0, .03), 11: g['R'] + (.05, .0, .01), 19: g['R'] + (.02, -.01, .07), 32: g['R']}); el(T, 'L', {0: g['L'], 5: g['L'] + (.0, .0, .04), 11: g['L'] + (.05, .0, .02), 19: g['L'] + (.0, -.01, .07), 32: g['L']})
    return T

def kacin_geri(R, yol=1.1, N=36):
    """Geriye kacinma. Yuklenme one, arka (sag) ayak 4'te kalkar, on ayak 8'de iter, 12 sag basar, 16 sol basar, 18 dip, 33 guard. Kok kok_y ile gider."""
    T, p, g = guard(R, N); T.olay = {'kopus': 8, 'inis': 12}; T.basan = {'R': [(0, 4), (12, N)], 'L': [(0, 7), (16, N)]}; h = lambda a: p[a]; y = yol / 1.1
    T.koy('kok_y', {0: 0, 2: 0, 8: -.32 * y, 12: -.74 * y, 20: -1.07 * y, 25: -yol, N: -yol})
    a, b = p['ay.L'], p['ay.R']; dunya_ayak(T, 'R', {0: b, 4: b, 12: b - yol}, 'y'); dunya_ayak(T, 'L', {0: a, 7: a, 11: a - .47 * yol, 16: a - yol}, 'y')
    T.koy('ky', {0: 0, 3: .05, 8: -.04, 13: .02, 18: -.05, 23: -.03, 33: 0}).koy('kz', {0: h('kz'), 3.5: -.20, 7: -.185, 10: -.145, 12: -.17, 16: -.25, 18: -.265, 33: h('kz')})
    T.koy('kyaw', {0: h('kyaw'), 8: -30, 18: -38, 30: h('kyaw')}).koy('gyaw', {0: h('gyaw'), 3: -30, 9: -44, 18: -40, 30: h('gyaw')}); G, K = yatik(p, 'g'), yatik(p, 'k')
    yatir(T, 'g', {0: G, 3: (25, 0), 8: (-4, 1), 12: (0, 1), 17: (27, 0), 19: (28, 0), 33: G}); yatir(T, 'k', {0: K, 3.5: (13, 0), 9: (-6, 0), 13: (0, 0), 18: (15, 0), 32: K})
    T.koy('begim', {0: 4, 4: 0, 10: 12, 18: 0, 30: 4})
    T.koy('az', {0: 0, 4: 0, 8: .07, 12: 0}, yan='R').koy('aeg', {0: -6, 4: -14, 8: -30, 12: -26, 15: -10, 19: -6}, yan='R').koy('az', {0: 0, 7: 0, 11.5: .08, 16: 0}, yan='L').koy('aeg', {0: 0, 4: 0, 7: -22, 11: -22, 16: -14, 19: 0}, yan='L').koy('diz', {0: 4, 9: 8, 18: 11, 32: 4})
    el(T, 'R', {0: g['R'], 5: g['R'] + (.0, .0, .02), 11: g['R'] + (.02, .05, .02), 19: g['R'] + (.0, .0, .06), 32: g['R']}); el(T, 'L', {0: g['L'], 5: g['L'] + (.0, .0, .02), 11: g['L'] + (.02, .05, .01), 19: g['L'] + (.0, .0, .06), 32: g['L']})
    return T

def olum_geri(R, N=66):
    """Gogse vurus, sirtustu olum. 0 darbe, 3-9 sag ayak geri adim, 12 diz bosalir, 21 kalca yerde, 27 sirt yerde (olay 'yere'), 31 eller, 45 sonrasi kipirtisiz. Kok yerinde; govde Hips ile gider."""
    T, p, g = guard(R, N); T.olay = {'darbe': 0, 'yere': 27}; T.basan = {'L': [(0, 8)], 'R': [(0, 3), (9, 13)]}; h = lambda a: p[a]
    T.koy('gyaw', {0: (h('gyaw'), (0, -11)), 4: -64, 6: -65, 14: -44, 22: -22, 30: -16}).koy('kyaw', {0: h('kyaw'), 1: -36, 6: -47, 14: -36, 24: -18, 32: -14})
    T.koy('gegim', {0: (h('gegim'), (0, -9)), 4: -26, 9: -26, 15: -36, 21: -58, 27: (-94, (-5, 0)), 30: -87, 34: -91, N: -91}).koy('gyat', {0: 0, 8: -5, 20: -3, 32: -4}).koy('kegim', {0: h('kegim'), 5: -8, 11: -12, 16: -26, 21: -46, 27: -84, 31: -90, N: -90}).koy('kyat', {0: 0, 20: 0, 32: -5})
    T.koy('begim', {0: 4, 2: 18, 7: -16, 14: -14, 21: -36, 27: -84, 28.5: -104, 32: -90, 36: -93}).koy('byaw', {0: 0, 3: 8, 10: -14, 30: -14}).koy('byat', {0: 0, 26: 0, 34: 22, 42: 26})
    T.koy('ky', {0: 0, 1: -.02, 6: -.17, 11: -.30, 16: -.45, 21: -.60, 27: -.70, 33: -.72}).koy('kz', {0: h('kz'), 4: -.10, 9: -.16, 13: -.28, 17: -.52, 21: (-.78, (-.06, 0)), 27: -.84, N: -.84}).koy('kx', {0: 0, 12: -.03, 27: 0})
    T.koy('ay', {0: h('ay.L'), 8: h('ay.L'), 14: .15, 22: .21, 27: .21, 34: .185}, yan='L').koy('az', {0: 0, 8: 0, 18: .02, 24: .15, 27: .16, 32: 0}, yan='L').koy('aeg', {0: 0, 8: 6, 16: 20, 24: 48, 28: 58, 34: 62}, yan='L').koy('ayaw', {0: h('ayaw.L'), 20: 5, 34: 30, 40: 34}, yan='L').koy('dizyat', {0: 0, 22: 0, 34: 14, 40: 18}, yan='L').koy('ax', {0: h('ax.L'), 20: 0, 34: .05}, yan='L')
    T.koy('ay', {0: -.26, 3: -.26, 9: -.50, 14: -.50, 20: -.34, 27: -.08, 35: .075}, yan='R').koy('az', {0: 0, 3: 0, 6: .05, 9: 0, 14: 0, 20: .06, 26: .10, 33: 0}, yan='R').koy('aeg', {0: -6, 3: -16, 6: -20, 9: -22, 13: -8, 18: 6, 26: 34, 35: 52}, yan='R').koy('ayaw', {0: 32, 14: 34, 28: 30, 38: 52}, yan='R').koy('dizyat', {0: 0, 18: 0, 28: 14, 38: 42}, yan='R').koy('ax', {0: h('ax.R'), 3: h('ax.R'), 9: .05, 14: .05, 35: .10}, yan='R')
    yere_koy(R, T, 19, 27); w = {q: np.array([p[a + '.' + q] for a in ('ex', 'ey', 'ez')]) for q in 'LR'}; dw = lambda q, t, *k: dunya_el(R, T, q, t, k)
    el(T, 'R', {0: g['R'], 1: dw('R', 1, *(w['R'] + (.025, -.02, -.03))), 3: dw('R', 3, *(w['R'] + (.12, -.08, -.10))), 7: dw('R', 7, .42, .10, 1.18), 13: dw('R', 13, .52, -.10, 1.16), 20: dw('R', 20, .56, -.38, .92), 27: dw('R', 27, .62, -.86, .42), 31: (dw('R', 31, .66, -1.0, .054), SERT), 34: dw('R', 34, .67, -1.01, .067), 37: dw('R', 37, .67, -1.02, .054), N: dw('R', N, .67, -1.02, .054)})
    el(T, 'L', {0: g['L'], 1: dw('L', 1, *(w['L'] + (.0, -.015, -.01))), 4: dw('L', 4, *(w['L'] + (.05, -.09, -.08))), 9: dw('L', 9, .34, .16, 1.24), 15: dw('L', 15, .46, -.02, 1.22), 21: dw('L', 21, .52, -.42, 1.02), 27: dw('L', 27, .56, -1.02, .58), 32: (dw('L', 32, .56, -1.30, .035), SERT), 35: dw('L', 35, .57, -1.31, .05), 38: dw('L', 38, .57, -1.32, .035), N: dw('L', N, .57, -1.32, .035)})
    T.koy('dyon', {0: 25, 5: 60, 20: 80, 30: 90}, yan='R').koy('dyon', {0: 12, 8: 50, 20: 80, 30: 90}, yan='L').koy('dile', {0: -.35, 14: -.35, 26: -1.4}, yan='R').koy('dile', {0: -.35, 14: -.35, 24: 1.6}, yan='L').koy('yumruk', {0: 1, 6: .5, 20: .2, 32: .3, 40: .35}, yan='L').koy('yumruk', {0: 1, 6: .5, 20: .15, 28: .04, 40: .08}, yan='R').koy('omuz', {0: 6, 3: -14, 12: 0, 30: 0}, yan='R').koy('bur', {0: 5, 20: 0}).koy('yere', {0: 0, 24: 0, 31: -1}, yan='L').koy('yere', {0: 0, 24: 0, 31: 1}, yan='R')
    return T

def olum_one(R, N=74):
    """Karna vurus, diz ustu cokup yuzustu olum. 0 darbe, 16 dizler yerde (olay 'diz'), 16-26 asili kalir, 38 gogus yerde (olay 'yere'), 50 sonrasi kipirtisiz."""
    T, p, g = guard(R, N); T.olay = {'darbe': 0, 'diz': 16, 'yere': 38}; T.basan = {'L': [(0, 5)], 'R': [(0, 8)]}; h = lambda a: p[a]
    T.koy('gyaw', {0: h('gyaw'), 6: -24, 16: -14, 28: -8, 38: 6}).koy('kyaw', {0: h('kyaw'), 8: -26, 16: -14, 38: 2}).koy('gegim', {0: (h('gegim'), (0, 8)), 4: 36, 9: 40, 16: 26, 21: 16, 25: 20, 31: 48, 38: (93, (6, 0)), 41: 87, 45: 90, N: 90}).koy('gyat', {0: 0, 8: -5, 22: 6, 40: 4}).koy('kegim', {0: h('kegim'), 5: 14, 10: 16, 16: 6, 22: 0, 27: 8, 33: 42, 38: 80, 42: 88, N: 88}).koy('kyat', {0: 0, 16: 3, 40: 4})
    T.koy('begim', {0: 4, 3: 0, 8: 38, 16: 44, 20: 30, 26: 34, 32: 44, 38: 78, 39.5: 92, 43: 84}).koy('byaw', {0: 0, 16: -8, 38: 6}).koy('byat', {0: 0, 34: 0, 42: -34, 48: -38})
    T.koy('ky', {0: 0, 4: -.05, 10: .08, 16: .22, 26: .25, 32: .42, 38: .72, 45: .785}).koy('kx', {0: 0, 16: -.02, 40: 0}).koy('kz', {0: h('kz'), 5: -.15, 10: -.27, 16: (-.46, (-.035, 0)), 19: -.475, 26: -.46, 32: -.56, 38: (-.84, (-.05, 0)), N: -.84})
    T.koy('ay', {0: h('ay.L'), 5: h('ay.L'), 11: .02, 16: -.14, 26: -.14, 32: -.15, 39: -.285, 45: -.338}, yan='L').koy('az', {0: 0, 5: 0, 10: .04, 16: 0, 27: 0, 31: .03, 36: .05, 42: .035, 49: .034}, yan='L').koy('aeg', {0: 0, 5: -20, 11: -50, 16: -74, 27: -76, 38: -120, 44: -135}, yan='L').koy('ayaw', {0: h('ayaw.L'), 16: 4, 44: 14}, yan='L').koy('parmak', {0: 1, 26: 1, 40: .15}, yan='L')
    T.koy('ay', {0: -.26, 8: -.26, 16: -.24, 26: -.24, 32: -.24, 39: -.285, 45: -.322}, yan='R').koy('az', {0: 0, 8: 0, 12: .02, 16: 0, 27: 0, 31: .025, 36: .05, 43: .042, 50: .036}, yan='R').koy('aeg', {0: -6, 8: -40, 16: -74, 27: -76, 38: -118, 44: -132}, yan='R').koy('ayaw', {0: 32, 16: 10, 44: 20}, yan='R').koy('parmak', {0: 1, 26: 1, 40: .15}, yan='R').koy('diz', {0: 4, 16: 8, 40: 6}).koy('dizyat', {0: 0, 30: 0, 42: 34}, yan='L').koy('dizyat', {0: 0, 30: 0, 43: 26}, yan='R')
    yere_koy(R, T, 13, 38); dw = lambda q, t, *k: dunya_el(R, T, q, t, k)
    el(T, 'R', {0: g['R'], 5: dw('R', 5, .06, .34, 1.12), 10: dw('R', 10, .03, .42, .92), 16: dw('R', 16, .05, .50, .74), 24: dw('R', 24, .12, .52, .70), 31: dw('R', 31, .30, .74, .46), **{t: dw('R', t, .42, .90, .030) for t in range(37, 47)}, N: dw('R', N, .42, .90, .030)})
    el(T, 'L', {0: g['L'], 5: dw('L', 5, .08, .34, 1.08), 10: dw('L', 10, .05, .38, .88), 16: dw('L', 16, .06, .46, .68), 24: dw('L', 24, .16, .50, .62), 31: dw('L', 31, .32, .98, .42), **{t: dw('L', t, .42 + .02 * u, 1.34 + .10 * u, .064) for t in range(36, 47) for u in [min(1, (t - 36) / 7)]}, N: dw('L', N, .44, 1.44, .064)})
    T.koy('dile', {0: -.35, 27: -.35, 36: 1.2}, yan='R').koy('dile', {0: -.35, 27: -.35, 36: -1.6}, yan='L').koy('dyon', {0: 25, 8: 50, 26: 60, 36: 90}, yan='R').koy('dyon', {0: 12, 8: 45, 26: 60, 36: 90}, yan='L').koy('yumruk', {0: 1, 5: .5, 26: .4, 34: .08, 40: .05, 48: .10}, yan='L').koy('yumruk', {0: 1, 5: .5, 26: .4, 36: .25, 48: .32}, yan='R').koy('omuz_z', {0: h('omuz_z.L'), 10: 0, 40: 6}, yan='L').koy('omuz_z', {0: h('omuz_z.R'), 10: 0, 40: 6}, yan='R').koy('yere', {0: 0, 30: 0, 36: 1}, yan='L').koy('yere', {0: 0, 30: 0, 36: -1}, yan='R')
    return T
