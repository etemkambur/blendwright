# -*- coding: utf-8 -*-
"""ONAYLI ornek ve kalite olcutu: Klok 19 (ref. Glock 19, 185 mm).
Yazim uzayi mm; Y namlu ucundan geriye, z = 0 sarjor tabani.
    blender -b --factory-startup -P ornek_klok19.py -- <cikti klasoru> [--tam]      (--tam: butun goruntuler + FBX + .blend)"""
import sys, os; sys.dont_write_bytecode = True
sys.path.insert(0, os.environ['BLENDWRIGHT_SKILLS'] + '/hard-surface/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)))
from sertyuzey import *
arg = sys.argv[sys.argv.index('--') + 1:]; CIKTI = os.path.abspath(arg[0])
temiz(); palet(on='MAT_Game_')
AD = 'Klok19'
HAREKET = {'Slide': ((0, 0, -32), (0, 0, 0)), 'Trigger': ((0, 0, 0), (-14, 0, 0)), 'Mag': ((0, -85, 0), (0, 0, 0))}

# ---- olculer: once tablolar, sonra parcalar
AX = 115.2                                     # namlu ekseni
RAKE = 20.3                                    # kabza egimi (derece)
TR = math.tan(math.radians(RAKE))
SB, ST = 102.7, 124.3                          # surgu alti / ustu
RAILH = 2.2                                    # alcak ust ray (gez-arpacik ustunden gorunur)
G_FRONT = [(10.2, 131.2), (12, 130.6), (20, 128.9), (30, 125.3), (40, 121.6), (50, 118.0), (56, 115.2), (60, 112.8), (66, 111.6), (76, 111.0), (86, 108.5), (94, 108.0)]     # kabza on kenari (z, y)
G_BACK = [(10.2, 177.0), (11.6, 180.2), (14, 182.7), (18, 184.7), (22, 184.0), (30, 180.9), (40, 175.8), (50, 170.9), (60, 166.9), (70, 162.9), (76, 161.3), (82, 161.0), (88, 162.8), (92, 165.4), (94, 167.0)]
G_WID = [(10.2, 30.6), (14, 30.0), (70, 30.0), (86, 28.4), (94, 27.6)]
MY0, MY1, MZ0 = 134.6, 167.6, 9.0               # sarjor govdesi: tabandaki on / arka y, taban z


def _mag(m):
    """Sarjor: hem Mag kemigi hem yere dusen ayri model."""
    m.secs([rrect2(w, yf, yb, 6.5, 11.0, z, n=5 if hi() else 3) for (w, yf, yb, z) in ((28.6, 134.0, 177.6, 0.2), (30.6, 132.6, 179.2, 1.8), (30.8, 132.4, 179.2, 5.0),
                                                                                    (30.8, 132.6, 178.8, 7.6), (29.4, 133.6, 178.0, 9.0))], 'GunPolymer')   # taban: kabzayla ayni koseler
    y0, y1 = MY0, MY1
    m.plate([(y0, 8), (y1, 8), (y1 - TR * 87, 96), (y0 - TR * 87, 96)], 22.2, 'GunPolymer', bevel=2.6, seg=3)
    if hi():                                    # arka yuzde sayim delikleri
        for i in range(4):
            z = 30 + i * 15.0; y = y1 - TR * (z - 8)
            m.cyl((0, y - 0.6, z), (0, y + 0.25, z + 0.1), 1.5, 'Black', seg=8)
    m.ycyl(114.4, 133.6, 4.95, 'Brass', 96.2, seg=16)
    m.ylathe([(104.6, 0.0), (106.0, 2.2), (109.8, 3.9), (114.4, 4.5), (114.4, 0.0)], 'Copper', z=96.2, seg=16)


def kur(col, lod):
    W = Model(col, AD, pivot=(147.0, 48.0), lod=lod, ek='Wpn_')
    W.bone('Slide', (0, 90, SB))
    W.bone('SightFront', (0, 11, ST), 'Slide'); W.bone('SightRear', (0, 163.5, ST), 'Slide')
    W.bone('Rail_Optic', (0, 129, ST), 'Slide'); W.bone('Socket_Optic', (0, 141, ST + RAILH), 'Slide')      # 141: Kizil Benek ayagi (y -41..+9) rayda, govdesi surgu arkasini 5 mm gecer
    W.bone('Trigger', (0, 99.0, 91.6))
    W.bone('Mag', (0, 151, 9.6), rot_x=RAKE)
    W.bone('Rail_Under', (0, 29, 86.0))
    W.bone('Socket_Muzzle', (0, 0, AX)); W.bone('Socket_Mag', (0, 151, 9.6), rot_x=RAKE); W.bone('Socket_Under', (0, 29, 78.6))
    W.bone('Grip_R', (0, 147, 48), rot_x=RAKE); W.bone('Grip_L', (15.5, 149, 42), rot_x=RAKE)

    def magwell():
        c = W.sub(); y0, y1 = MY0 - 0.6, MY1 + 0.6
        c.plate([(y0 + TR * 12, -3), (y1 + TR * 12, -3), (y1 - TR * 89, 98), (y0 - TR * 89, 98)], 23.4, 'Black'); return c

    # ---------------- govde: ust cerceve + tetik korkulugu (gercek delik) + kabza (kesit loft), tek parca polimer
    p = W.part('Root')
    up = W.sub()
    prof = rnd([(5.0, SB), (4.2, 95.5, 2.2), (7.6, 87.6, 3), (30, 86.0), (56.0, 86.0, 2), (60.6, 83.6, 3), (61.0, 60.0, 2.5), (59.4, 57.4, 1.2),
                (64.0, 56.6, 3), (101.5, 56.6, 9), (110.5, 60.4, 3), (118, 67), (140, 75), (158, 78.5), (161.6, 84.0, 4), (165.0, 91.0, 6), (173.0, 96.6, 4),
                (177.2, 98.4, 1.8), (176.6, 101.8, 1.5), (173.0, SB)], n=6)
    up.plate(prof, 28.0, 'GunPolymer')
    c = W.sub()
    c.plate(rnd([(68.6, 85.9, 3), (68.4, 61.0, 6), (106.6, 61.0, 8.5), (106.9, 76.2, 2.5), (90.5, 85.9, 3)], n=6), 44, 'GunPolymer')
    thin = [(57.5, 84.4), (88.0, 84.4), (108.0, 73.0), (112.5, 60.0), (112.5, 53.0), (57.5, 53.0)]
    for sx in (1, -1): c.plate(thin, 10, 'GunPolymer', x=sx * 13.4)
    up.cut(c, self_union=True)
    up.cut(magwell())
    up.bevel_sharp(1.3, 3, 50.0)
    if hi():                                                                            # toz kapaginda yan oluk + ray bolumunun basamagi
        c = W.sub()
        for sx in (1, -1):
            groove(c, 9.0, 93.2, 46.0, 93.2, 1.7, sx * 13.1, sx * 16, 'GunPolymer')
            groove(c, 48.6, 87.2, 48.6, 101.0, 1.2, sx * 13.4, sx * 16, 'GunPolymer')
        up.cut(c, self_union=True)
    p.add(up)
    g = W.sub()
    rings = []
    for zz in (10.2, 11.6, 14, 18, 24, 32, 42, 52, 60, 68, 76, 82, 88, 94):
        rings.append(rrect2(lerp_tab(G_WID, zz), lerp_tab(G_FRONT, zz), lerp_tab(G_BACK, zz), 6.5, 12.0, zz, n=6 if hi() else 3))
    g.secs(rings, 'GunPolymer')
    g.cut(magwell())
    c = W.sub(); c.xcyl(-20, 20, 2.3, 'Black', 178.6, 15.6, seg=14)                     # kayis deligi (kabza arka alti)
    g.cut(c)
    p.add(g)
    st, hb = (3.4, 1.0) if hi() else (6.8, 1.9)                                         # kalip doku: yanlarda kabarik kareler (uzak surumde seyrek, iri)
    z = 18.0
    while z < 67:
        yf, yb = lerp_tab(G_FRONT, z) + 9.0, lerp_tab(G_BACK, z) - 12.5
        n = int((yb - yf) / st)
        for i in range(n + 1):
            y = yf + (yb - yf) * i / max(n, 1)
            for sx in (1, -1):
                x0 = sx * (lerp_tab(G_WID, z) / 2 - 0.3); x1 = x0 + sx * 0.75
                p.box(min(x0, x1), max(x0, x1), y - hb, y + hb, z - hb, z + hb, 'GunPolymer')
        z += st
    for i in range(9 if hi() else 5):                                                   # on ve arka kayista yatay disler
        z = 18.0 + i * (5.2 if hi() else 10.4)
        yf = lerp_tab(G_FRONT, z); yb = lerp_tab(G_BACK, z)
        p.box(-8.0, 8.0, yf - 0.55, yf + 0.6, z - 1.0, z + 1.0, 'GunPolymer', bevel=0.3 if hi() else 0.0)
        p.box(-7.0, 7.0, yb - 0.6, yb + 0.55, z - 1.0, z + 1.0, 'GunPolymer', bevel=0.3 if hi() else 0.0)
    W.done(p)

    # ---------------- namlu (32 dilim, gercek namlu agzi) + hazne blogu (kovan penceresinden gorunur) + yay kilavuzu
    b = W.part('Root')
    b.ylathe([(40, 0.0), (40, 4.5), (0.7, 4.5), (0, 5.1), (0, 6.6), (0.9, 7.3), (73, 7.3), (73, 0.0)],
             lambda k: 'Black' if k < 2 else 'SteelDark', z=AX, seg=32)
    b.box(-9.3, 9.3, 72.0, 101.4, 107.0, ST - 0.25, 'SteelDark', bevel=0.9, seg=2)
    b.ylathe([(1.6, 0.0), (1.6, 3.2), (9, 3.2), (9, 0.0)], 'GunPolymer', z=SB + 4.3, seg=16)
    W.done(b)

    # ---------------- cerceve ayrintilari: sokme mandali, surgu tutucu, sarjor dugmesi, pimler
    d = W.part('Root')
    for sx in (1, -1):
        d.plate(rnd([(84.3, 99.2, .6), (88.7, 98.6, .6), (87.6, 90.8, .6), (83.3, 91.4, .6)], n=2), 1.8, 'GunMetal', bevel=0.4, x=sx * 14.3)
        d.screw(sx * 14.0, 99.0, 91.6, 1.9, 'GunSteel', proud=0.3, slot=False)
        d.screw(sx * 14.3, 150.0, 79.4, 1.5, 'GunSteel', proud=0.3, slot=False)
    d.plate(rnd([(120.4, 102.3, 1), (131.2, 102.3, 1.2), (131.6, 98.4, 1.2), (125.0, 96.5, 1), (120.4, 97.6, .8)], n=3), 2.2, 'GunMetal', bevel=0.6, seg=2, x=14.7)
    d.plate(rnd([(117.6, 95.6, .6), (134.4, 95.6, .6), (134.4, 93.6, .6), (117.6, 93.6, .6)], n=2), 1.5, 'GunPolymer', bevel=0.5, x=14.5)                # mandal siperi
    mr = W.sub()
    mr.plate(rnd([(120.6, 73.4, 1.2), (130.8, 74.4, 1.2), (131.8, 64.2, 1.2), (121.6, 63.2, 1.2)], n=3), 3.6, 'GunPolymer', bevel=0.8, seg=2, x=14.6)
    if hi():
        c = W.sub()
        for i in range(5):
            y = 122.6 + i * 1.9
            c.box(15.9, 17.5, y, y + 0.9, 60, 76, 'GunPolymer')
        mr.cut(c)
    d.add(mr)
    W.done(d)

    # ---------------- surgu: kutu kesit, pahli ust, namlu ve yay yuvasi, kovan penceresi, on / arka tirtik
    s = W.part('Slide')
    A = mirror_x([(12.1, SB), (12.75, SB + 0.9), (12.75, 119.8), (10.7, 123.5), (8.3, ST)])
    body = W.sub()
    nose = lambda z: 1.1 + max(0.0, SB + 4.0 - z) * 0.75
    body.secs([sec(nose, A), sec(175.5, A)], 'GunMetal')
    c = W.sub()
    c.ycyl(-3, 60, 7.75, 'GunMetal', AX, seg=24)
    c.ycyl(-3, 12, 3.75, 'GunMetal', SB + 4.3, seg=16)
    c.box(-16, 4.6, 73.0, 101.6, ST - 7.8, 130, 'GunMetal'); c.box(-16, -8.0, 73.0, 101.6, ST - 13.6, 130, 'GunMetal')
    body.cut(c, self_union=True)
    body.bevel_sharp(0.6, 3, 45.0)
    if hi():
        c = W.sub()
        for i in range(7):
            for y in (18.5 + i * 5.2, 137.3 + i * 5.0):
                for sx in (1, -1):
                    c.plate([(y, SB + 1.6), (y + 2.8, SB + 1.6), (y + 2.8, ST - 4.2), (y, ST - 4.2)], 1.7, 'GunMetal', x=sx * 12.95)
        body.cut(c)
    s.add(body)
    s.plate(rnd([(101.8, ST - 5.8, .6), (117.0, ST - 5.8, .8), (117.0, ST - 8.6, .8), (101.8, ST - 8.6, .6)], n=2), 1.2, 'GunSteel', bevel=0.3, x=-12.5)   # tirnak
    s.box(-8.6, 8.6, 175.1, 176.0, SB + 2.0, ST - 3.6, 'GunPolymer', bevel=0.35)                                                                   # arka kapak
    s.ycyl(175.7, 176.25, 2.3, 'GunSteel', SB + 9.6, seg=12)
    W.done(s)
    f = W.part('SightFront')
    f.plate([(7.2, ST - 0.2), (8.4, ST + 3.9), (13.2, ST + 3.9), (14.2, ST - 0.2)], 3.6, 'GunMetal', bevel=0.4)
    f.ycyl(13.5, 14.3, 0.95, 'White', ST + 2.3, seg=10)
    W.done(f)
    r = W.part('SightRear')
    r.plate(rnd([(157.2, ST - 0.2), (159.0, ST + 2.6, 1), (169.2, ST + 2.6, .5), (169.2, ST - 0.2)]), 19.0, 'GunMetal', bevel=0.7)
    for sx in (1, -1):
        r.box(2.1 if sx > 0 else -8.6, 8.6 if sx > 0 else -2.1, 162.4, 169.2, ST + 2.4, ST + 5.2, 'GunMetal', bevel=0.4)
        r.ycyl(169.0, 169.5, 0.9, 'White', ST + 3.8, x=sx * 5.3, seg=10)
    W.done(r)

    # ---------------- tetik (emniyet dilli)
    tg = W.part('Trigger')
    path = spline([(98.6, 93.5), (98.0, 86.0), (96.4, 77.5), (93.4, 69.5), (89.6, 63.6)], 3)
    tg.plate(taper(path, 6.6, 3.4), 7.6, 'GunPolymer', bevel=1.2, seg=2)
    tg.plate(taper([(q[0] - 1.5, q[1] - 0.4) for q in path[2:]], 2.6, 1.8), 2.2, 'GunPolymer', bevel=0.5)
    W.done(tg)

    # ---------------- sarjor, raylar (kemikle gizlenir / acilir)
    m = W.part('Mag'); _mag(m); W.done(m)
    ro = W.part('Rail_Optic'); ro.rail(102.5, 156, ST - 0.2, height=RAILH + 0.2); W.done(ro)                 # kovan penceresinin arkasindan geze kadar
    ru = W.part('Rail_Under', bevel=(0.4, 2))                                                               # toz kapaginin one dogru yukselen altina kama taban (ray onu havada kalmasin)
    ru.rail_base([9.0, 12.0, 18.0, 24.0, 30.5], 86.0, lambda y: lerp_tab([(9.0, 89.6), (12.0, 88.2), (18.0, 87.7), (24.0, 87.2), (30.5, 86.3)], y), 'GunPolymer', wt=8.4, wb=10.6)
    W.done(ru)
    ru = W.part('Rail_Under'); ru.rail(9, 56, 86.0, down=True); W.done(ru)

    W.finalize()
    if lod == 0: W.static('MagDrop', _mag, origin=(0, 151, 9.6), rot_x=RAKE)
    return W


r = kur_lod(kur, AD)
S = denetle(r, butce=(10000, 15000), boy=185, hareket=HAREKET,
             izin=('Slide',))                                                   # surgu namlu ve hazne blogunu icine alir: ic ice gecme disaridan gorunmez
s = Studyo(r, CIKTI, guc=1.9)
if '--tam' in arg:
    s.hepsi(HAREKET); blend_kaydet(os.path.join(CIKTI, AD + '.blend'))
    if not S: disa_aktar(r, CIKTI)                                              # sorunlu model disari cikmaz
else:
    s.cek('sag'); s.cek('on34'); s.cek('arka34', 'arka34_gri', gri=True)
