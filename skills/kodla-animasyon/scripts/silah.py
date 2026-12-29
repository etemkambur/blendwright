# -*- coding: utf-8 -*-
"""Iki elle silah: silah oncu, eller izleyici.

    S = Silah(); o = S.ekle(R, S.kukla()); R = Karakter(arm, govde); R.silah = S         # Silah kemigi Hand.R'nin, Sarjor kemigi Silah'in cocugu
    T = nisan(R); act = R.pisir('Rifle_Aim_Loop', T); denetle(R, act, T); silah_denetle(R, act, T, o)

Silah uzayi (m, 1,7 m insan): kabzanin ortasi 0; x sola, y geriye (namlu -y), z yukari. Yer 'sx sy sz' gogus uzayinda, yon 'syaw syat segim' kok uzayinda.
Oyunda silah Hand.R'nin altindaki 'Silah' yuvasina takilir; sag el hep silahtadir (tut.R=1), yuvanin yeri klipte hic degismez."""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
import rig as K1
from anim import *
from anim import D, r_, PARMAK
import klipler as KL

def el_yonu(y, z):
    """El kemigi: y bilekten parmaklara, z avucun baktigi yon."""
    y = Vector(y).normalized(); z = Vector(z); z = (z - y * z.dot(y)).normalized(); return Matrix((y.cross(z), y, z)).transposed()

def _ince(q, v, avuc=Vector((0, .08, .03))):
    """Tutusu avuc ortasi cevresinde kaydirir ve dondurur. v: (sola mm, geriye mm, yukari mm, yaw, yat, egim)."""
    G, t = q; G2 = D(*v[3:]) @ G; return G2, t + G @ avuc + Vector(v[:3]) / 1000 - G2 @ avuc
PARM = ('isaret', 'orta', 'yuzuk', 'serce', 'basp', 'basyan')                             # her parmagin kapanmasi; 'el' sozlugundeki sira

class Silah:
    ince = dict(sag=(7.4, 24.4, -14.0, -7.6, -1.7, -7.9), sol=(11.6, 1.9, 3.4, -2.1, -1.1, 6.1), sarjorde=(-3.1, 15.4, -.6, 11.1, 10.6, -1.4), surguda=(7.2, -.9, 6.9, 17.2, 8.1, 4.2))      # tutus_uydur ciktisi (kukla tufek)
    el = dict(sag=(.3, .7, .7, .7, 1, -45), sol=(.2, .6, .6, .6, .5, 30), sarjorde=(0, .6, .6, .7, 1, -30), surguda=(.5, .1, 0, 0, 1, -15))
    dipcik = Vector((0, .30, .055))                                                       # omuza dayanan yer
    ac = .10                                                                              # el yer degistirirken silahtan ne kadar uzaklasir
    yuva = Vector((0, -.125, .045))                                                       # sarjorun oturdugu yer
    def __init__(s, el_boyu=.080, avuc=.034, kabza_egim=12, on=(0, -.285, .078), on_kalin=.024, on_yaw=-42, on_yat=-34):
        """el_boyu: bilekten avuc ortasina. avuc: el kemiginden kabza eksenine. on: sol elin tuttugu yer; on_yaw: parmaklarin namluya gore saga donmesi; on_yat: avucun alttan sola dogru sarmasi."""
        a = r_(kabza_egim); G = el_yonu((0, -math.cos(a), -math.sin(a)), (1, 0, 0)); s.sag = (G, -G.col[1] * el_boyu - G.col[2] * avuc)
        q = Matrix.Rotation(r_(on_yat), 3, 'Y') @ Matrix.Rotation(r_(on_yaw), 3, 'Z'); G = q @ el_yonu((0, -1, 0), (0, 0, 1)); s.sol = (G, Vector(on) - G.col[1] * el_boyu - G.col[2] * (on_kalin + .018))
        G = el_yonu((-.10, -.80, .55), (-1, 0, .1)); s.sarjorde = (G, Vector((0, -.004, -.085)) - G.col[1] * el_boyu - G.col[2] * .034)          # sarjor uzayinda
        G = el_yonu((-.25, -.85, .45), (-1, 0, .15)); s.surguda = (G, Vector((.024, -.07, .085)) - G.col[1] * (el_boyu + .035) - G.col[2] * .012)
        for a, v in s.ince.items(): setattr(s, a, _ince(getattr(s, a), v))
             # sol yandaki surgu dugmesi
    def sarjor(s, p, k): return D(0, 0, p['megim']).to_quaternion(), Vector((p['mx'], -p['my'], p['mz'])) * k
    def cerceve(s, p, gogus, GO, k): return D(p['syaw'], p['syat'], p['segim']), gogus + GO @ Vector((p['sx'], -p['sy'], p['sz'])) * k
    def yer(s, p, gogus, GO, k):
        WR, WP = s.cerceve(p, gogus, GO, k); s.son = (WR, WP); g = lambda G, t: (WR @ G, WP + WR @ t * k); G, t = s.sol; M = D(0, 0, p['megim'])
        for a, (G2, t2) in ((p['sarj.L'], (M @ s.sarjorde[0], s.yuva + Vector((p['mx'], -p['my'], p['mz'])) + M @ s.sarjorde[1])), (p['surgu.L'], s.surguda)):
            a = min(1., a)
            if a > 1e-4: c1, c2 = t - G.col[2] * s.ac, t2 - G2.col[2] * s.ac; t = t * (1 - a) ** 3 + c1 * 3 * a * (1 - a) ** 2 + c2 * 3 * a * a * (1 - a) + t2 * a ** 3; G = oran(G, G2, a)      # el once avucunun tersine uzaklasir, sonra gider, avucuyla yaklasir
        return {'.R': g(*s.sag), '.L': g(G, t)}
    def ekle(s, R, aglar):
        """Silah ve Sarjor kemiklerini kurar, aglari {'Silah': ag, 'Sarjor': ag} (silah uzayinda) kemige rijit baglar. Klip pisirmeden once; sonra Karakter'i yeniden kur."""
        assert 'Silah' not in R.arm.data.bones, 'Silah kemigi zaten var: ikinci silahi ayri dosyada kur ya da agini ayni Silah kemigine rijit bagla'
        arm = R.arm; k = R.s; H = arm.data.bones['Hand.R'].matrix_local; G, t = s.sag; M = H @ (Matrix.Translation(t * k) @ G.to_4x4()).inverted(); vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; arm.hide_set(False); arm.select_set(True); vl.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); e = arm.data.edit_bones
        for ad, ust, m in (('Silah', 'Hand.R', M), ('Sarjor', 'Silah', M @ Matrix.Translation(s.yuva * k))): b = e.new(ad); b.head = (0, 0, 0); b.tail = (0, .1 * k, 0); b.matrix = m; b.length = .1 * k; b.parent = e[ust]; b.use_connect = False
        bpy.ops.object.mode_set(mode='OBJECT'); C = []
        for ad, m in aglar.items(): m.transform(M @ Matrix.Scale(k, 4)); o = bpy.data.objects.new(ad + 'Ag', m); bpy.context.scene.collection.objects.link(o); K1.yaz(o, arm, [ad], np.ones((len(m.vertices), 1))); o['renk'] = (.20, .62, .32, 1.) if ad == 'Silah' else (.95, .80, .20, 1.); C.append(o)
        return C
    def kukla(s):
        """Bakmak icin kutulardan tufek. Gercek silahta kabza, on kabza ve sarjor yerini kendi modelinden olc."""
        def kutu(V, F, a, b, c, kes=0.):                                                   # a: x yari genislik, b: (y0, y1), c: ((z alt, z ust) y0'da, (z alt, z ust) y1'de)
            n = len(V); [V.append((x, y, z)) for y, (z0, z1) in zip(b, c) for x, z in ((-a, z0), (a, z0), (a, z1), (-a, z1))]; F += [(n, n + 1, n + 2, n + 3), (n + 7, n + 6, n + 5, n + 4), (n, n + 4, n + 5, n + 1), (n + 1, n + 5, n + 6, n + 2), (n + 2, n + 6, n + 7, n + 3), (n + 3, n + 7, n + 4, n)]
        V, F = [], []
        for a, b, c in ((.021, (-.22, .08), ((.045, .118), (.045, .105))), (.017, (.08, .30), ((.045, .098), (-.045, .092))), (.024, (-.47, -.22), ((.056, .104), (.050, .110))), (.010, (-.66, -.47), ((.074, .094), (.074, .094))), (.013, (-.68, -.64), ((.070, .098), (.070, .098))), (.007, (-.62, -.60), ((.09, .135), (.09, .135))), (.012, (-.14, .03), ((.118, .134), (.118, .134))), (.015, (-.020, .022), ((-.012, .05), (-.02, .05))), (.015, (-.006, .036), ((-.065, -.01), (-.07, -.01))), (.004, (-.075, -.02), ((.014, .020), (.014, .020)))): kutu(V, F, a, b, c)
        S = bpy.data.meshes.new('Silah'); S.from_pydata(V, [], F); V, F = [], []; kutu(V, F, .013, (-.034, .034), ((-.075, .02), (-.075, .02))); kutu(V, F, .013, (-.045, .024), ((-.15, -.072), (-.15, -.072))); M = bpy.data.meshes.new('Sarjor'); M.from_pydata(V, [], F); M.transform(Matrix.Translation(s.yuva))
        for m in (S, M): bm = __import__('bmesh').new(); bm.from_mesh(m); __import__('bmesh').ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(m); bm.free()
        return {'Silah': S, 'Sarjor': M}

# ---------------------------------------------------------------- yer bulma
def omuza(R, T, t, ek=(-.065, .080, .004)):
    """O karede dipcik sag omuz cukuruna otursun: (sx, sy, sz). ek: omuz ekleminden (disa, ileri, yukari) kayma; govde ve silah yonu yazildiktan sonra cagir."""
    R.uzanma, R.eluzan = {}, {}; p = T.kare(t); _, Y, _, _ = R.kur(p); GO = D(p['gyaw'], p['gyat'], p['gegim']); WR = D(p['syaw'], p['syat'], p['segim']); gy = D(p['gyaw']); S = Y['UpperArm.R'] / R.s + gy @ Vector((-ek[0], -ek[1], ek[2])); w = GO.transposed() @ (S - WR @ R.silah.dipcik - Y['UpperChest'] / R.s); return np.array((w.x, -w.y, w.z))
def silah_yaz(T, K):
    """K: {kare: (sx, sy, sz) | (yer, SERT)}"""
    for i, a in enumerate(('sx', 'sy', 'sz')): T.koy(a, {t: (float(v[0][i]), v[1]) if isinstance(v, tuple) and len(v) == 2 else float(v[i]) for t, v in K.items()})
def sarjor_ofset(R, T, t, h):
    """Kok uzayindaki h (sola, ileri, yukari) yerine sarjoru goturen (mx, my, mz)."""
    R.uzanma, R.eluzan = {}, {}; R.kur(T.kare(t)); WR, WP = R.silah.son; w = WR.transposed() @ (Vector((h[0], -h[1], h[2])) - WP / R.s) - R.silah.yuva; return np.array((w.x, -w.y, w.z))

# ---------------------------------------------------------------- klipler
def _durus(S, N, dongu=False):
    """Atis durusu: sol ayak onde, dizler kirik, govde hafif one, sag omuz geride."""
    T = Tablo(N, dongu); T.basan = {'L': [(0, N)], 'R': [(0, N)]}
    T.koy('kz', -.065).koy('ky', .02).koy('kyaw', -28).koy('kegim', 5).koy('gyaw', -30).koy('gegim', 15).koy('begim', 24).koy('byaw', -8).koy('byat', -21)
    T.koy('ay', .17, yan='L').koy('ax', .0, yan='L').koy('ayaw', 0, yan='L').koy('ay', -.17, yan='R').koy('ax', .03, yan='R').koy('ayaw', 38, yan='R').koy('diz', 4, yan='LR').koy('aeg', 0, yan='LR')
    T.koy('tut', 1, yan='LR').koy('dyon', 24, yan='LR').koy('omuz', 14, yan='LR').koy('yumruk', .6, yan='LR').koy('omuz_z', 5, yan='R')      # sag dirsek 55'e acilinca ateste silah govdeye 44 mm girdi
    for c, l, r in zip(PARM, S.el['sol'], S.el['sag']): T.koy(c, l, yan='L').koy(c, r, yan='R')
    T.koy('syaw', 0).koy('syat', 0).koy('segim', 0); return T

def nisan(R, N=90):
    """Nisan dongusu: tek nefes. Namlu hedefte kalir, silah omuzla birlikte iner cikar."""
    T = _durus(R.silah, N, True); y = N / 2
    T.koy('gegim', {0: 15.6, y: 14.2}).koy('gyat', {10: .4, y + 10: -.4}).koy('kz', {0: -.067, y: -.063}).koy('kx', {12: -.004, y + 12: .004}).koy('omuz_z', {0: 4.4, y: 6}, yan='R').koy('begim', {0: 24.4, y: 23.4}, gec=4)
    T.koy('segim', {4: .35, y + 4: -.35}).koy('syaw', {20: .25, y + 20: -.25}); silah_yaz(T, {t: omuza(R, T, t) for t in range(0, N, 5)}); return T

def _nisandan(R, N):
    """Nisanin 0. karesinden N karelik tek seferlik tablo: butun silah klipleri burada baslar ve biter. (Tablo, poz)"""
    p = nisan(R).kare(0); T = Tablo(N); T.basan = {'L': [(0, N)], 'R': [(0, N)]}
    for a, v in p.items():
        if not a.startswith('kok'): T.koy(a.split('.')[0], v, yan=a[-1] if '.' in a else None)
    return T, p

def ates(R, N=14):
    """Tek atis. Beklenti yok: 1. karede tepe, 6. karede hafif asma, 11'de oturur. Silah, omuz 1, gogus 2, bas 3 kare geriden gelir."""
    T, p = _nisandan(R, N); T.olay = {'ates': 0}; q = lambda a, e, **k: T.koy(a, {t: (p[a + ('.' + k['yan'] if k else '')] + (v[0] if isinstance(v, tuple) else v), v[1]) if isinstance(v, tuple) else p[a + ('.' + k['yan'] if k else '')] + v for t, v in e.items()}, **k)
    q('sy', {0: 0, 1: (-.020, SERT), 2.5: -.013, 6: .0018, 11: 0}); q('sz', {0: 0, 1: (.004, SERT), 3: .003, 7: 0}); q('segim', {0: 0, 1: (-2.4, SERT), 2: -2.6, 6: .25, 11: 0}); q('syaw', {0: 0, 1.5: -.5, 6: 0})
    q('omuz', {0: 0, 2: -5, 7: .4, 11: 0}, yan='R'); q('gegim', {0: 0, 3: -1.6, 8: .2, 12: 0}); q('gyaw', {0: 0, 3: -1.8, 8: .2, 12: 0}); q('begim', {0: 0, 4: -2.2, 9: .2, 13: 0}); q('ky', {0: 0, 3: -.004, 10: 0}); q('isaret', {0: 0, 1: (.22, SERT), 3: .2, 8: 0}, yan='R')
    return T

def sarjor(R, N=66):
    """Sarjor degistirme: 6 silah egilir, 13 sol el sarjorde, 17 cikar, 28 kemerde (yeni sarjor ayni ag), 41 yuvanin altinda, 45 TEK karede oturur, 52 surgu dugmesi, 60 nisan. olay: cik, otur, surgu."""
    T, p = _nisandan(R, N); T.olay = {'cik': 17, 'otur': 45, 'surgu': 52}; h = lambda a: p[a]
    T.koy('segim', {0: h('segim'), 6: -14, 10: -17, 17: -15, 28: -18, 40: -16, 44: -18, 45: (-22, SERT), 48: -17, 52: -13, 53: -15, 63: h('segim')}).koy('syat', {0: 0, 7: -24, 28: -28, 44: -26, 52: -16, 62: 0}).koy('syaw', {0: h('syaw'), 8: 10, 28: 14, 45: 10, 62: h('syaw')})
    T.koy('gegim', {0: h('gegim'), 8: 11, 28: 15, 42: 11, 46: 9, 62: h('gegim')}).koy('byat', {0: h('byat'), 8: -6, 48: -6, 62: h('byat')}).koy('gyaw', {0: h('gyaw'), 10: -26, 28: -20, 44: -28, 62: h('gyaw')}).koy('begim', {0: h('begim'), 7: 28, 28: 34, 42: 28, 52: 24, 63: h('begim')}).koy('byaw', {0: h('byaw'), 8: 4, 28: 14, 42: 4, 62: h('byaw')}).koy('kz', {0: h('kz'), 10: -.072, 28: -.080, 45: -.070, 47: -.076, 62: h('kz')})
    a = omuza(R, T, 0); silah_yaz(T, {0: a, 8: a + (.03, .02, -.035), 28: a + (.035, .02, -.05), 44: a + (.02, .045, -.035), 45: (a + (.02, .042, -.018), SERT), 48: a + (.015, .05, -.034), 54: a + (.0, .045, -.025), 60: a + (0, .012, -.004), 64: a})
    T.koy('sarj', {0: 0, 3: 0, 12: 1, 52: 1, 54: 0}, yan='L').koy('surgu', {0: 0, 47.5: 0, 52: 1, 54: 1, 60.5: 0}, yan='L')      # sarj, surgu 1 iken gizlice 0'a iner: el sarjorden dugmeye dogrudan gider
    c = sarjor_ofset(R, T, 28, (.21, .21, .95)); K = {0: (0, 0, 0), 15: (0, 0, 0), 17: (0, .0, -.05), 20: (.02, 0, -.16), 28: c, 31: c, 38: (.03, -.01, -.16), 41: (.004, 0, -.095), 44: (0, 0, -.075), 45: ((0, 0, 0), SERT), N: (0, 0, 0)}
    for i, a in enumerate(('mx', 'my', 'mz')): T.koy(a, {t: (float(v[0][i]), v[1]) if len(v) == 2 else float(v[i]) for t, v in K.items()})
    T.koy('megim', {0: 0, 17: 0, 21: 20, 28: 80, 31: 80, 38: 16, 42: 0}).koy('dyon', {0: h('dyon.L'), 12: 26, 28: 40, 45: 22, 60: h('dyon.L')}, yan='L')
    E = R.silah.el; a = lambda q: (*[min(.1, x) for x in E[q][:4]], 0, E[q][5])                                      # acik el; basparmak yakindaki tutusun yaninda kalir, yoksa silahin icinden savrulur
    for i, c in enumerate(PARM): T.koy(c, {t: v[i] for t, v in {0: E['sol'], 4: a('sol'), 8: a('sarjorde'), 13: E['sarjorde'], 45: E['sarjorde'], 48.5: a('sarjorde'), 52: E['surguda'], 54: E['surguda'], 56: a('surguda'), 60: a('sol'), 65: E['sol']}.items()}, yan='L')
    T.koy('omuz', {0: h('omuz.L'), 28: -8, 44: 8, 60: h('omuz.L')}, yan='L').koy('dile', {0: -.35, 14: -.35, 26: -1.6, 33: -1.6, 42: -.35}, yan='L')
    return T

def nisanli_yuru(R, hiz=1.1, N=30):
    """Nisan alarak ileri yuruyus: bacaklar yuruyusten, kalca alcak ve duz; ustte govde sabit, namlu hedefte."""
    Y = KL.yuruyus(hiz, N); A = nisan(R).kare(0); T = Tablo(N, True); T.hiz = hiz; v = hiz / T.fps; T.basan = Y.basan; b = 17.; a0 = .235
    for a in ('aeg', 'az', 'parmak'): T.k.update({a + y: Y.k[a + y] for y in ('.L', '.R')})
    T.koy('ay', {0: (a0, LIN), b: a0 - v * b, 23.5: -.09, 28: a0 + .02}).koy('ax', {0: (-.035, LIN), b: -.035, 23.5: -.022}).koy('ayaw', 6).koy('diz', 4)
    T.koy('kz', {0: -.082, 3.5: -.089, 8.5: -.070}, 1).koy('kx', {7: .016}, -1).koy('ky', .01).koy('kyaw', {0: -14, 1: -19, 16: -9}).koy('kyat', {5.5: -3}, -1).koy('kegim', 6)
    T.koy('gyaw', {3: -29, 18: -31}).koy('gyat', {6.5: .8}, -1).koy('gegim', {0: 15.4, 4: 16.4, 9: 15}, 1).koy('begim', {4: 24.5, 10: 23.5}, 1).koy('byaw', A['byaw']).koy('byat', A['byat'])
    for a in ('tut', 'dyon', 'omuz', 'omuz_z', 'yumruk') + PARM:
        for y in 'LR': T.k.pop(a + '.' + y, None)
        T.koy(a, A[a + '.L'], yan='L'); T.koy(a, A[a + '.R'], yan='R')
    T.koy('segim', {5: .5, 11: -.4}, 1).koy('syaw', {4: .5}, -1); m = np.mean([omuza(R, T, t) for t in range(N)], axis=0); silah_yaz(T, {t: omuza(R, T, t) * .6 + m * .4 for t in range(0, N, 3)}); return T

# ---------------------------------------------------------------- denetim
def adalar(X, m):
    """Agin her kapali parcasi ayri BVH: kutular birbirine girince icteki yuzler sayimi bozmasin."""
    from mathutils.bvhtree import BVHTree
    u = list(range(len(X))); G = {}
    def f(i):
        while u[i] != i: u[i] = u[u[i]]; i = u[i]
        return i
    for e in m.edges: u[f(e.vertices[0])] = f(e.vertices[1])
    [G.setdefault(f(p.vertices[0]), []).append(tuple(p.vertices)) for p in m.polygons]; V = [Vector(x) for x in X]; return [BVHTree.FromPolygons(V, F) for F in G.values()]
def isaretli(X, B, uzak=.05, d=Vector((.31, .17, .93))):
    """Noktalarin silaha uzakligi: + disarida, - icerde."""
    O = np.empty(len(X))
    for i, x in enumerate(X):
        v = Vector(x); m = uzak
        for b in B:
            q = b.find_nearest(v, uzak)
            if q[0] is not None: h = b.ray_cast(v, d); m = min(m, -q[3] if h[0] is not None and h[1].dot(d) > 0 else q[3])
        O[i] = m
    return O
def tutus_uydur(R, silah, aglar, hangi, sinir=None, sure=45, tohum=3, bas=(0, 0, 0, 0, 0, 0)):
    """Gercek silahta eli yerine oturtur: yer (6 deger) + her parmagin kapanmasi, el silaha girmeden degsin. ~45 sn.
    aglar: silah uzayinda ag listesi (kukla().values() ya da kendi modelin). hangi: 'sag' | 'sol' | 'sarjorde' | 'surguda'. sinir: {'isaret': (en az, en cok)}.
    Kaba yer once Silah(...) ile dogru olmali (5 cm icinde). bas: aramaya buradan basla. Ciktiyi Silah.ince[hangi] ve Silah.el[hangi] icine yaz; ekle() bundan SONRA."""
    import random, time
    rg = random.Random(tohum); k = R.s; yn = '.R' if hangi == 'sag' else '.L'; F = ('Index', 'Middle', 'Ring', 'Little', 'Thumb'); sinir = {**({'isaret': (0, .4)} if hangi == 'sag' else {'isaret': (0, .5), 'orta': (0, .6)} if hangi == 'surguda' else {}), **(sinir or {})}
    G, t = getattr(silah, hangi); t = t + silah.yuva if hangi == 'sarjorde' else t; B = [b for m in aglar for b in adalar([v.co for v in m.vertices], m)]; P0 = Tablo(4).kare(0); kim = K1_baskin(R.o); R._ik()
    def coz(**kw): R.uzanma, R.eluzan = {}, {}; R.yaz({**P0, **{a + yn: v for a, v in kw.items()}}); bpy.context.view_layer.update(); H = np.array(R.arm.pose.bones['Hand' + yn].matrix.inverted()); return (K1.al(R.o) @ H[:3, :3].T + H[:3, 3]) / k
    I = {f: [i for i, n in enumerate(kim) if n.startswith(f) and n.endswith(yn)] for f in ('Hand',) + F}; E = {f: {} for f in F}
    for c in np.arange(0, 1.01, .1):
        c = round(float(c), 2); X = coz(yumruk=c); H = X[I['Hand']]; [E[f].__setitem__((c,), X[I[f]]) for f in F[:4] if sinir.get(PARMAK[f], (0, 1))[0] <= c <= sinir.get(PARMAK[f], (0, 1))[1]]
        for by in range(-45, 61, 15): E['Thumb'][(c, by)] = coz(basp=c, basyan=by)[I['Thumb']]
    def tut(v):
        g, w = _ince((G, t), v); g, w = np.array(g).T, np.array(w); D_ = 1000 * isaretli(H @ g + w, B).min(); T = 3 * max(0, -D_ - 2) ** 2 + max(0, D_) ** 2; O = [D_]; P = []
        for f in F:
            en = None
            for a, X in E[f].items(): d = 1000 * isaretli(X @ g + w, B); b = 3 * max(0, -d.min() - 1.5) ** 2 + .25 * max(0, d.min()) ** 2 + .08 * max(0, np.sort(d)[:max(3, len(d) // 5)].mean()) ** 2; en = (b, a, d.min()) if en is None or b < en[0] else en
            T += en[0]; P += en[1]; O.append(en[2])
        return T + sum(r * x * x for r, x in zip((.02, .02, .02, .05, .05, .05), v)) + 60 * sum(max(0, abs(P[i] - P[i + 1]) - .21) for i in (1, 2)), P, O      # komsu parmaklar birbirinden cok ayrilmasin
    b = list(bas); en = tut(b); print('TUTUS', hangi, 'once: avuc ve parmaklar mm (- icerde)', [round(float(x), 1) for x in en[2]]); s = 1.; t1 = time.time()
    while time.time() - t1 < sure:
        c = [x + rg.gauss(0, s * m) * (rg.random() < .5) for x, m in zip(b, (6, 6, 6, 8, 8, 8))]; q = tut(c); (b, en, s) = (c, q, min(1.5, s * 1.3)) if q[0] < en[0] else (b, en, max(.05, s * .985))
    print('TUTUS', hangi, 'sonra:', [round(float(x), 1) for x in en[2]], '\n  ince', tuple(round(x, 1) for x in b), '\n  el', tuple(en[1]), flush=True); return b, en[1], en[2]
def K1_baskin(o): return [o.vertex_groups[max(v.groups, key=lambda g: g.weight).group].name for v in o.data.vertices]

def silah_denetle(R, act, T, aglar):
    """Pismis klipte: el silahtan ne kadar kayiyor, bilek ne kadar bukuluyor ve buruluyor, kol yetisiyor mu, silah govdeye giriyor mu, dirsek acisi."""
    from mathutils.bvhtree import BVHTree
    sc = bpy.context.scene; ata(R.arm, act); P = R.arm.pose.bones; k = R.s; O = {}; S = []; kay = []; bil = []; bur = []; gir = []; par = []; el_ = []; kim = [R.o.vertex_groups[max(v.groups, key=lambda g: g.weight).group].name for v in R.o.data.vertices]; elv = {y: np.array([i for i, n in enumerate(kim) if n.endswith(y) and n.startswith(('Hand', 'Thumb', 'Index', 'Middle', 'Ring', 'Little'))]) for y in ('.L', '.R')}; ad = [g.name for g in R.o.vertex_groups]; go = np.array([not ad[max(v.groups, key=lambda g: g.weight).group].startswith(('Hand', 'LowerArm', 'UpperArm', 'Shoulder', 'Thumb', 'Index', 'Middle', 'Ring', 'Little')) and 'ElbowHalf' not in ad[max(v.groups, key=lambda g: g.weight).group] for v in R.o.data.vertices]); U = K1.ucgen(R.o); U = U[go[U].all(1)]
    for t in range(T.N + 1):
        sc.frame_set(t); p = T.kare(0 if T.dongu and t == T.N else t); R.uzanma, R.eluzan = {}, {}; _, Y, _, _ = R.kur(p); kok = P['Root'].matrix @ R.arm.data.bones['Root'].matrix_local.inverted()
        for y in ('.L', '.R'):
            H, L = P['Hand' + y].matrix, P['LowerArm' + y].matrix; hh, ll = H.to_3x3().normalized(), L.to_3x3().normalized()
            if p['tut' + y] > .999: WR, WP = R.silah.cerceve(p, Y['UpperChest'], D(p['gyaw'], p['gyat'], p['gegim']), k); w = R.silah.yer(p, Y['UpperChest'], D(p['gyaw'], p['gyat'], p['gegim']), k)[y]; kay.append(((H.translation - kok @ w[1]).length, t, y))
            bil.append((math.degrees(hh.col[1].angle(ll.col[1])), t, y)); q = hh.col[1].rotation_difference(ll.col[1]).to_matrix() @ hh; f = (R.R0['LowerArm' + y].transposed() @ R.R0['Hand' + y]); f = ll @ f; f = f.col[1].rotation_difference(ll.col[1]).to_matrix() @ f; a = q.col[2].angle(f.col[2]); bur.append((math.degrees(a), t, y)); el_.append((R.eluzan.get(y, 0), t, y))
        X = K1.al(R.o); bv = BVHTree.FromPolygons(X.tolist(), U.tolist())
        for o in aglar if t % 3 == 0 or T.N < 20 or len(T.olay) > 1 else ():                                      # el ve parmak silahin icinde mi
            sv = adalar(K1.al(o), o.data)
            for y in elv: [par.append((-float(d_), t, kim[i])) for i, d_ in zip(elv[y], isaretli(X[elv[y]], sv, .03 * k)) if d_ < 0]
        for o in aglar:
            for v in K1.al(o):
                q, n, _, u = bv.find_nearest(Vector(v), .2)
                if q is not None and (Vector(v) - q).dot(n) < 0: h = bv.ray_cast(Vector(v), Vector((0, 0, -1))); gir.append((u, t, o.name)) if h[0] is not None and h[1].z < 0 else None
    f = lambda A, c=1: (round(max(A)[0] * c, 1), *max(A)[1:]) if A else 0
    O = dict(el_kayma_mm=f(kay, 1000), kol_uzama=f(el_, 100), bilek_bukum=f(bil), bilek_burulma=f(bur), silah_govdede_mm=f(gir, 1000), el_silahin_icinde_mm=f(par, 1000)); S += ['%s silahin %.0f mm icinde, kare %d' % (max(par)[2], 1000 * max(par)[0], max(par)[1])] if par and max(par)[0] > .006 * k else []; S += ['el silahtan %.1f mm kayiyor, kare %d%s' % (1000 * max(kay)[0], *max(kay)[1:])] if kay and max(kay)[0] > .003 * k else []; S += ['bilek %.0f derece bukuk, kare %d%s' % max(bil)] if max(bil)[0] > 75 else []; S += ['bilek %.0f derece buruk, kare %d%s' % max(bur)] if max(bur)[0] > 95 else []; S += ['silah govdeye %.0f mm giriyor, kare %d %s' % (1000 * max(gir)[0], *max(gir)[1:])] if gir and max(gir)[0] > .012 * k else []
    print('SILAH %s: %s %s' % (act.name, O, S or 'SORUN YOK'), flush=True); return O, S
