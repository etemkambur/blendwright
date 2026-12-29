# -*- coding: utf-8 -*-
"""Kodla animasyon: tablo -> egri -> poz -> her kareye anahtar. blendwright:rig'in kurdugu insan rig'i ustunde calisir (AyakTut IK, -Y'ye bakar, solu +X, metre).

    R = Karakter(arm, o); T = Tablo(N=30, dongu=True)
    T.koy('kz', {0: -.04, 3: -.05, 8: -.02, 11: -.01}, yarim=1)       # yarim=1: ikinci yari ayni; -1: ikinci yari ters isaretli (saga sola giden her sey)
    T.koy('ay', {0: (.22, LIN), 18: -.53, 25: 0}, yan='L')              # sol; sag kendiliginden yarim dongu sonra
    act = R.pisir('Walk_Loop', T); denetle(R, act, T); serit(R, act, range(0, 30, 4), "C:/.../serit.png"); fbx_klipler(yol, arm, [o], [act], {"Walk_Loop": T})

Isaretler (karakterin kendi yonleri): ileri +, yukari +, SOLA +. Donus: egim + one, yaw + sola doner, yat + sola yatar (sol kalca alcalir).
Uzunluklar 1,7 m'lik insana goredir; R.s ile olceklenir. Butun parametreler: PARAM."""
import bpy, math, json, os, re, numpy as np
from mathutils import Vector, Matrix, Quaternion
from bpy_extras import anim_utils
import rig as K1

PARAM = {
    'kok_x': 'kok sola (m)', 'kok_y': 'kok ileri (m)', 'kok_z': 'kok yukari', 'kok_yaw': 'kok donus',
    'kx': 'kalca yana', 'ky': 'kalca ileri', 'kz': 'kalca yukari', 'kyaw': 'kalca donus', 'kyat': 'kalca yatma', 'kegim': 'kalca one egim',
    'gyaw': 'gogus donus (karakter uzayi, kalcadan bagimsiz)', 'gyat': 'gogus yatma', 'gegim': 'gogus egim', 'byaw': 'bas donus', 'byat': 'bas yatma', 'begim': 'bas egim',
    # yan basina (.L .R)
    'ax': 'ayak disa kayma', 'ay': 'ayak ileri', 'az': 'ayak yukari', 'aeg': 'ayak egimi: + burun yukari (topuk ustunde doner), - topuk yukari (parmak kokunde doner)', 'ayaw': 'ayak burnu disa', 'parmak': '1: topuk kalkarken parmaklar yerde duz kalir', 'diz': 'diz disa (derece)',
    'kol': 'ust kol one +/arkaya - (dikeyden)', 'yan': 'ust kol govdeden aciklik', 'ic': 'on kol ice donuk bukulur (derece)', 'dirsek': 'dirsek bukumu, 0 duz', 'bilek': 'bilek avuca +', 'bur': 'el kendi ekseninde, + avuc asagi', 'yumruk': '0 acik, 1 yumruk', 'omuz': 'koprucuk one +', 'omuz_z': 'koprucuk yukari +',
    'el': 'el IK etkisi 0-1', 'ex': 'el gogus uzayinda disa', 'ey': 'el ileri', 'ez': 'el yukari', 'dyon': 'dirsek yonu: 0 asagi, 90 disa', 'dunya': '1: ex ey ez kok uzayinda (vurusta el hedefte kalsin), 0: gogus uzayinda',
    'dile': 'dirsek yonunun ileri payi (durusta -.35); yatan govdede kol yana ya da basa uzaninca dirsegi yere paralel tutar',
    'yere': 'el yere yatar: 1 avuc asagi, -1 avuc yukari (dusen govdede; bilek yeri 3-4 cm yukarida olsun)',
    'dizyat': 'dizi bacagin kendi ekseninde disa cevirir (yatan bacakta diz bununla yana duser)', 'isaret': 'isaret parmagi: -1 yumruk ile ayni, 0 duz, 1 kapali (tetik)',
    'basp': 'basparmak: -1 yumruk ile ayni, 0 acik, 1 kapali', 'basyan': 'basparmak kokten yana acilir (derece)',
    'orta': 'orta parmak, -1 yumruk ile ayni', 'yuzuk': 'yuzuk parmagi, -1 yumruk ile ayni', 'serce': 'serce parmak, -1 yumruk ile ayni',
    'gevsek': 'ayak 0: tabani yere gore, 1: baldirdan sarkar (yan yatan, havada kalan bacak)', 'burun': 'gevsek ayagin asagi bukulmesi (derece)',
    # silah (silah.py): silah oncu, eller izleyici
    'sx': 'silah gogus uzayinda sola', 'sy': 'silah ileri', 'sz': 'silah yukari', 'syaw': 'namlu sola (kok uzayi)', 'syat': 'silah ustu sola yatar', 'segim': 'namlu asagi +', 'mx': 'sarjor yuvasindan sola', 'my': 'sarjor ileri', 'mz': 'sarjor yukari', 'megim': 'sarjor egimi',
    'tut': '1: el silahtaki yerinde', 'sarj': '1: sol el sarjorde', 'surgu': '1: sol el surguda'}
YAN = ['ax', 'ay', 'az', 'aeg', 'ayaw', 'parmak', 'diz', 'kol', 'yan', 'ic', 'dirsek', 'bilek', 'bur', 'yumruk', 'omuz', 'omuz_z', 'el', 'ex', 'ey', 'ez', 'dyon', 'dunya', 'dile', 'yere', 'dizyat', 'isaret', 'orta', 'yuzuk', 'serce', 'basp', 'basyan', 'gevsek', 'burun', 'tut', 'sarj', 'surgu']
PARMAK = {'Index': 'isaret', 'Middle': 'orta', 'Ring': 'yuzuk', 'Little': 'serce', 'Thumb': 'basp'}
VAR = {'parmak': 1., 'yan': 12., 'ic': 15., 'dirsek': 18., 'yumruk': .25, 'dyon': 20., 'isaret': -1., 'orta': -1., 'yuzuk': -1., 'serce': -1., 'basp': -1., 'dile': -.35, 'burun': 35.}
LIN, SERT = 'lin', 'sert'                                               # LIN: bu anahtardan sonrakine sabit hiz. SERT: bu anahtara yavaslamadan carpar

# ---------------------------------------------------------------- egri
def egri(A, t, N=None):
    """A: {kare: deger | (deger, LIN|SERT|(sol egim, sag egim))}. Egim: birim/kare, None: kendiliginden. N verilirse dongu. Ara deger Auto Clamped gibi: uc noktada yatay, hedefi asmaz. LIN parcanin egimi komsuya tasinir, hiz sicramaz."""
    k = sorted(A); x = np.array(k, float); y = np.array([A[i][0] if isinstance(A[i], tuple) else A[i] for i in k], float); f = [A[i][1] if isinstance(A[i], tuple) else '' for i in k]; t = np.atleast_1d(np.asarray(t, float))
    if len(k) == 1: return np.full(len(t), y[0])
    if N: x = np.r_[x[-1] - N, x, x[0] + N]; y = np.r_[y[-1], y, y[0]]; f = [f[-1]] + f + [f[0]]; t = (t - k[0]) % N + k[0]
    h = np.diff(x); d = np.diff(y) / h; n = len(x); so = np.zeros(n); sa = np.zeros(n)          # sol ve sag egim
    if N: h2, d2 = np.r_[h[-2], h, h[1]], np.r_[d[-2], d, d[1]]
    else: h2, d2 = np.r_[h[0], h, h[-1]], np.r_[0., d, 0.]
    for i in range(n):
        a, b, ha, hb = d2[i], d2[i + 1], h2[i], h2[i + 1]; s = 0. if a * b <= 0 else 3 * (ha + hb) / ((2 * hb + ha) / a + (hb + 2 * ha) / b); so[i] = sa[i] = s
        if isinstance(f[i], (tuple, list)): so[i], sa[i] = (s if e is None else e for e in f[i])
        if f[i] == SERT: so[i], sa[i] = 1.5 * a, 0. if a * b <= 0 else min(abs(b), abs(a)) * np.sign(b)
    for i in range(n - 1):
        if f[i] == LIN:
            so[i] = sa[i] = so[i + 1] = d[i]
            if f[i + 1] != SERT: sa[i + 1] = d[i]
    if N: sa[0], so[0], so[-1], sa[-1] = sa[-2], so[-2], so[1], sa[1]
    i = np.clip(np.searchsorted(x, t, 'right') - 1, 0, n - 2); u = np.clip((t - x[i]) / h[i], 0, 1); H = h[i]
    return (2*u**3 - 3*u**2 + 1) * y[i] + (u**3 - 2*u**2 + u) * H * sa[i] + (3*u**2 - 2*u**3) * y[i + 1] + (u**3 - u**2) * H * so[i + 1]

class Tablo:
    """Butun kanallar. Kareler 0..N; dongude N = 0'in aynisi, anahtar olarak yazilmaz."""
    def __init__(s, N, dongu=False, fps=30): s.N, s.dongu, s.fps, s.k = N, dongu, fps, {}; s.elle = set(); s.basan = {}; s.olay = {}; s.hiz = 0.
    def koy(s, ad, A, yarim=0, yan=None, gec=0., kat=1., ek=0.):
        """yan: 'L' 'R' ya da 'LR' (ikisi ayni). Dongude yalniz 'L' verilirse sag, yarim dongu sonra ayni hareketi yapar. gec: kac kare geriden gelsin. kat, ek: deger*kat+ek (kucuk asimetri icin)."""
        if not isinstance(A, dict): A = {0: A}
        A = dict(A)
        if yarim:
            for t, v in list(A.items()): assert t < s.N / 2, 'yarim tablo 0..N/2 araliginda olmali'; A[t + s.N / 2] = (v[0] * yarim, v[1]) if isinstance(v, tuple) else v * yarim
        assert not (s.dongu and max(A) >= s.N), 'dongude son kare yazilmaz (%s)' % ad
        def yaz(q, kay): s.k[q] = (A, gec + kay, kat, ek)
        if yan == 'R': s.elle.add(ad)
        assert not (s.dongu and yan == 'L' and ad in s.elle), "%s: dongude once yan='L', sonra yan='R'. Tek basina L sagi da doldurur, yazdigin sagi ezer" % ad
        if ad in YAN:
            if yan is None: yan = 'L' if s.dongu else 'LR'
            for y in yan: yaz(ad + '.' + y, 0.)
            if s.dongu and yan == 'L': yaz(ad + '.R', s.N / 2)
        else: assert ad in PARAM, ad; yaz(ad, 0.)
        return s
    def al(s, ad, t):
        if ad not in s.k: return np.full(np.shape(np.atleast_1d(t)), VAR.get(ad.split('.')[0], 0.))
        A, g, kat, ek = s.k[ad]; t = np.atleast_1d(np.asarray(t, float)) - g; return egri(A, t if s.dongu else np.clip(t, min(A), max(A)), s.N if s.dongu else None) * kat + ek
    def dondur(s, t, N):
        """t karesindeki pozdan N karelik dongu tablosu; ustune kucuk salinim eklenir (havada dongu)."""
        Y = Tablo(N, True, s.fps); p = s.kare(t); [Y.koy(a.split('.')[0], v, yan=a[-1] if '.' in a else None) for a, v in p.items() if not a.startswith('kok')]; Y.elle.clear(); return Y
    def adlar(s): return [a for a in PARAM if a not in YAN] + [a + y for a in YAN for y in ('.L', '.R')]
    def kare(s, t): return {a: float(s.al(a, t)[0]) for a in s.adlar()}
    def yerde(s, yan, t):
        """basan['L'] = [(ilk, son), ...] bu karelerde ayak yere basar. Dongude sag, yarim dongu sonradir."""
        B = s.basan.get(yan) or ([(a + s.N / 2, b + s.N / 2) for a, b in s.basan.get('L', [])] if s.dongu else [])
        return any(a - 1e-6 <= u <= b + 1e-6 for a, b in B for u in ((t, t + s.N, t - s.N) if s.dongu else (t,)))

# ---------------------------------------------------------------- donus
r_ = math.radians
def D(yaw=0, yat=0, egim=0): return (Matrix.Rotation(r_(yaw), 3, 'Z') @ Matrix.Rotation(r_(yat), 3, 'Y') @ Matrix.Rotation(r_(egim), 3, 'X'))
def cati(y, z):
    """Y ekseni y, Z ekseni z'ye olabildigince yakin donus."""
    y = Vector(y).normalized(); z = Vector(z); z = (z - y * z.dot(y)).normalized(); x = y.cross(z); return Matrix((x, y, z)).transposed()
def oran(A, B, k): return A.to_quaternion().slerp(B.to_quaternion(), k).to_matrix()

class Karakter:
    def __init__(s, arm, o, kok=True):
        s.silah = None; s.arm, s.o = arm, o; s.B = arm.data.bones; s.s = s.B['UpperLeg.L'].head_local.z / .93
        if kok and 'Root' not in s.B: s._kok()
        s.R0 = {b.name: b.matrix_local.to_3x3() for b in s.B}; s.p0 = {b.name: b.matrix_local.translation.copy() for b in s.B}; s.ust = {b.name: b.parent.name if b.parent else None for b in s.B}
        s.sira = [b.name for b in s.B if 'Half' not in b.name]                                    # ebeveyn hep once gelir
        P = K1.nokta(o); a = P[(P[:, 2] < .03 * s.s) & (P[:, 0] > 0)]; s.topuk = Vector((s.p0['Foot.L'].x, a[:, 1].max() - .012 * s.s, 0)); s.dirsek0 = math.degrees(s.R0['UpperArm.L'].col[1].angle(s.R0['LowerArm.L'].col[1])); s.boy = {y: (s.B['UpperArm' + y].length, s.B['LowerArm' + y].length) for y in ('.L', '.R')}; s.bacak = s.B['UpperLeg.L'].length + s.B['LowerLeg.L'].length
        if arm.animation_data: arm.animation_data.action = None
        s._ik(); s._taban()
    def _kok(s):
        """Yerde, donussuz kok kemik. Deri kemigi degil ama cocugu deri kemigi oldugu icin FBX'e gider. Kok hareketi yalniz bundadir; yerinde klipte kipirdamaz."""
        vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; s.arm.hide_set(False); s.arm.select_set(True); vl.objects.active = s.arm; bpy.ops.object.mode_set(mode='EDIT'); e = s.arm.data.edit_bones; k = e.new('Root'); k.head = (0, 0, 0); k.tail = (0, .2, 0); k.use_deform = False
        for b in e:
            if b.parent is None and b != k: b.parent = k; b.use_connect = False
        bpy.ops.object.mode_set(mode='OBJECT'); s.B = s.arm.data.bones
    def _ik(s): [K1.ik(s.arm, a + y, v) for a, v in (('AyakTut', 1), ('ElTut', 0)) for y in ('.L', '.R')]      # bacak IK, kol FK (el hedefi kur() icinde cozulur)
    # -------- bir karenin pozu
    def kur(s, p):
        """p: Tablo.kare(t). Butun kemiklerin armature uzayindaki yeri ve donusu -> (R, T). Once hesap, sonra tek seferde yazilir."""
        k = s.s; R, T = {}, {}; kok = Matrix.Rotation(r_(p['kok_yaw']), 3, 'Z'); kt = Vector((p['kok_x'] * k, -p['kok_y'] * k, p['kok_z'] * k))
        KA, GO, BA = D(p['kyaw'], p['kyat'], p['kegim']), D(p['gyaw'], p['gyat'], p['gegim']), D(p['byaw'], p['byat'], p['begim'])
        G = {'Root': Matrix.Identity(3), 'Hips': KA, 'Spine': oran(KA, GO, .35), 'Chest': oran(KA, GO, .7), 'UpperChest': GO, 'Neck': oran(GO, BA, .5), 'Head': BA}
        yer = lambda b: T[s.ust[b]] + R[s.ust[b]] @ (s.R0[s.ust[b]].transposed() @ (s.p0[b] - s.p0[s.ust[b]]))
        def koy(b, Rb, t=None): R[b] = Rb; T[b] = yer(b) if t is None else t
        koy('Root', s.R0['Root'], Vector((0, 0, 0))); koy('Hips', KA @ s.R0['Hips'], s.p0['Hips'] + Vector((p['kx'], -p['ky'], p['kz'])) * k)
        for b in ('Spine', 'Chest', 'UpperChest', 'Neck', 'Head'):
            if b in s.R0: koy(b, G[b] @ s.R0[b])
        gy = Matrix.Rotation(r_(p['gyaw']), 3, 'Z'); S_ = s.silah and s.silah.yer(p, T['UpperChest'], GO, k)
        for y, m in (('.L', 1), ('.R', -1)):
            q = lambda a: p[a + y]
            # kol
            koy('Shoulder' + y, GO @ Matrix.Rotation(-m * r_(q('omuz')), 3, 'Z') @ Matrix.Rotation(-m * r_(q('omuz_z')), 3, 'Y') @ s.R0['Shoulder' + y]); ua, la = s.boy[y]; S = yer('UpperArm' + y)
            c = Matrix.Rotation(-r_(q('kol')), 3, 'X'); d = gy @ c @ Vector((m * math.sin(r_(q('yan'))), 0, -math.cos(r_(q('yan'))))); z = gy @ c @ Vector((0, -1, 0)); z = Matrix.Rotation(m * r_(q('ic')), 3, d) @ z; UA = cati(d, z); LA = UA @ Matrix.Rotation(r_(q('dirsek')), 3, 'X')
            tu = q('tut') if S_ else 0.
            if max(q('el'), tu) > 1e-4:                                                                    # iki kemikli cozum; 'el' ile FK arasinda gecis
                W = Vector((m * q('ex'), -q('ey'), q('ez'))) * k; W = (T['UpperChest'] + GO @ W).lerp(W, q('dunya'))
                if tu: W = W.lerp(S_[y][1], tu)
                v = W - S; s.eluzan[y] = v.length / (ua + la); L = min(v.length, .985 * (ua + la)); v.normalize(); a = math.acos(max(-1, min(1, (ua*ua + L*L - la*la) / (2*ua*L)))); g = r_(q('dyon')); e = gy @ Vector((m * math.sin(g), -q('dile'), -math.cos(g))); e = (e - v * e.dot(v)).normalized()
                E = S + v * ua * math.cos(a) + e * ua * math.sin(a); U2 = cati(E - S, -e); L2 = cati(S + v * L - E, -e); ee = max(q('el'), tu); UA, LA = oran(UA, U2, ee), oran(LA, L2, ee)
            koy('UpperArm' + y, UA); koy('LowerArm' + y, LA)
            koy('Hand' + y, LA @ s.R0['LowerArm' + y].transposed() @ s.R0['Hand' + y] @ Matrix.Rotation(m * r_(q('bur')), 3, 'Y') @ Matrix.Rotation(r_(q('bilek')), 3, 'X')); f = q('yumruk')
            if q('yere'): v = R['LowerArm' + y].col[1].copy(); v.z = 0; w = float(np.clip((v.length - .25) / .35, 0, 1)); w = w * w * (3 - 2 * w); R['Hand' + y] = oran(R['Hand' + y], cati(v, (0, 0, -1 if q('yere') > 0 else 1)), w * min(1, abs(q('yere')))) if w else R['Hand' + y]      # on kol dikken elin yonu belirsiz: yatinca devreye girer
            if tu: R['Hand' + y] = oran(R['Hand' + y], S_[y][0], tu)
            for a, w in (('Index', (68, 90, 55)), ('Middle', (75, 92, 55)), ('Ring', (78, 92, 55)), ('Little', (80, 90, 55)), ('Thumb', (18, 35, 45))):
                f = q(PARMAK[a]); f = q('yumruk') if f < 0 else f
                for i in range(3):
                    b = '%s%d%s' % (a, i + 1, y)
                    if b in s.R0: koy(b, R[s.ust[b]] @ s.R0[s.ust[b]].transposed() @ s.R0[b] @ (Matrix.Rotation(m * r_(q('basyan')), 3, 'Z') if b[:6] == 'Thumb1' and q('basyan') else Matrix.Identity(3)) @ Matrix.Rotation(r_(w[i] * f * (lambda c: c + (1 - c) * min(1, max(0, (f - .6) / .1)))(.8 + .1 * 'Index Middle Ring Little Thumb'.split().index(a))), 3, 'X'))
            # ayak: temas noktasi yerinde kalarak doner
            t = 'AyakTut' + y; ay = Matrix.Rotation(m * r_(q('ayaw')), 3, 'Z'); eg = q('aeg'); F = ay @ Matrix.Rotation(-r_(eg), 3, 'X'); A0 = s.p0['Foot' + y]; b0 = s.p0['Toes' + y]; h0 = Vector((m * s.topuk.x, s.topuk.y, 0)); ref = Vector((m * q('ax'), -q('ay'), q('az') - float(np.interp(eg, *s.bat)))) * k
            yt = ref + b0 + (F @ (A0 - b0) if eg <= 0 else ay @ (h0 - b0) + F @ (A0 - h0)); koy(t, F @ s.R0[t], yt)
            H = T['Hips'] + R['Hips'] @ (s.R0['Hips'].transposed() @ (s.p0['UpperLeg' + y] - s.p0['Hips'])); d = (yt - H).normalized(); yan = Matrix.Rotation(r_(.5 * p['kyaw'] + .5 * m * q('ayaw') + m * q('diz')), 3, 'Z') @ Vector((1, 0, 0)); n = d.cross(yan).normalized(); n = Matrix.Rotation(m * r_(q('dizyat')), 3, d) @ n if q('dizyat') else n; koy(t.replace('Tut', 'TutYon'), s.R0[t.replace('Tut', 'TutYon')], (H + yt) / 2 + n * .5 * k)
            s.uzanma[y] = (yt - H).length / s.bacak
            if q('gevsek') > 1e-4:                                                                         # baldira gore ayak: bilek yeri degismez
                a_, b_ = s.B['UpperLeg' + y].length, s.B['LowerLeg' + y].length; v = yt - H; L = min(v.length, .999 * s.bacak); n = (n - d * n.dot(d)).normalized(); c = max(-1, min(1, (a_*a_ + L*L - b_*b_) / (2*a_*L))); sh = (yt - (H + d * a_ * c + n * a_ * math.sqrt(1 - c*c))).normalized(); on = (n - sh * n.dot(sh)).normalized(); w = r_(q('burun')); bu = on * math.cos(w) + sh * math.sin(w); ut = on * math.sin(w) - sh * math.cos(w)
                R[t] = oran(F, Matrix(((-bu).cross(ut), -bu, ut)).transposed(), q('gevsek')) @ s.R0[t]
            koy('Toes' + y, None, Vector()); R['Toes' + y] = r_(eg * q('parmak')) if eg < 0 else 0.       # ayaga gore: X donusu
        return R, T, kok, kt
    def yaz(s, p):
        """Pozu kemiklere yazar (goruntu gunceller). (matrix_basis'ler) sozluk doner."""
        s.uzanma, s.eluzan = {}, {}; R, T, kok, kt = s.kur(p); Q, L = {}, {}; P = s.arm.pose.bones
        for b in s.sira:
            if b == 'Sarjor' and s.silah: Q[b], L[b] = s.silah.sarjor(p, s.s); continue
            if b == 'Root': Q[b] = kok.to_quaternion(); L[b] = kt; continue
            if b.startswith('Toes'): Q[b] = Matrix.Rotation(-R[b], 3, 'X').to_quaternion() if b in s.R0 else None; continue
            if b not in R: continue
            u = s.ust[b]
            if b.startswith(('AyakTut', 'Hips')): L[b] = s.R0[b].transposed() @ (T[b] - s.p0[b]); Q[b] = (s.R0[b].transposed() @ R[b]).to_quaternion(); continue        # ebeveyni Root: durusta donussuz
            Q[b] = ((s.R0[u].transposed() @ s.R0[b]).transposed() @ R[u].transposed() @ R[b]).to_quaternion()
        for b in Q:
            P[b].rotation_mode = 'QUATERNION'; P[b].rotation_quaternion = Q[b]
            if b in L: P[b].location = L[b]
        return Q, L
    def uzan(s, T, t, yan, hedef, oran_=.97):
        """O karede omuzdan hedefe (sahne x, ileri, yukari; m) dogru, kolun oran_ kadari acilmis bilek yeri: (disa, ileri, yukari). 'dunya'=1 ile kullan. Yumruk hedefini elle tahmin etme: kol ya bukuk kalir ya kilitlenir."""
        s.uzanma, s.eluzan = {}, {}; _, Y, _, _ = s.kur(T.kare(t)); y = '.' + yan; S = Y['UpperArm' + y] / s.s; v = (Vector((hedef[0], -hedef[1], hedef[2])) - S).normalized(); W = S + v * oran_ * sum(s.boy[y]) / s.s; return (W.x if yan == 'L' else -W.x), -W.y, W.z
    def _taban(s):
        """Topuk kalkinca ya da burun kalkinca derinin yere ne kadar battigini ag uzerinde olcer; kur() ayagi o kadar kaldirir."""
        s.bat = ([-90, 90], [0., 0.]); T = Tablo(12); E = [-75, -60, -50, -40, -30, -20, -10, 0, 8, 16, 24, 32, 40]; Z = []
        ag = {g.index for g in s.o.vertex_groups if g.name in ('Foot.L', 'Toes.L')}; i = np.array([v.index for v in s.o.data.vertices if v.groups and max(v.groups, key=lambda g: g.weight).group in ag])
        for e in E: T.koy('aeg', e).koy('kz', -.05); s.uzanma, s.eluzan = {}, {}; s.yaz(T.kare(0)); bpy.context.view_layer.update(); Z.append(K1.al(s.o)[i][:, 2].min() / s.s)
        s.bat = (E, [min(0., z - Z[7]) for z in Z]); print('ayak derisi yere batma (mm):', dict(zip(E, [round(-1000 * z) for z in s.bat[1]])))
    # -------- klip
    def pisir(s, ad, T, kok=False, aralik=None):
        """Tabloyu her kareye anahtar olarak yazar, Action doner. Dongude kare N = kare 0.
        kok=True: Root kemigi T.hiz (m/sn, 1,7 m'lik insan) ile ilerler ya da tablodaki kok_x/kok_y/kok_z'yi izler (hiz ile kok_y birlikte verilmez). kok=False: Root yerinde durur. aralik: (ilk, son) tablonun yalniz o parcasi (zipla: basla, in)."""
        assert not (kok and T.hiz and 'kok_y' in T.k), '%s: hiz de kok_y de verilmis, biri otekini ezer; birini sil' % ad
        s._ik()
        a0, a1 = aralik or (0, T.N); n = a1 - a0; F = range(a0, a1 + 1); V = {}; U = []
        for t in F:
            p = T.kare(0 if T.dongu and t == T.N else t)
            if not kok: p['kok_x'] = p['kok_y'] = p['kok_z'] = p['kok_yaw'] = 0.
            elif T.hiz: p['kok_y'] = T.hiz * t / T.fps
            Q, L = s.yaz(p)
            for b, q in Q.items(): e = V.setdefault((b, 'rotation_quaternion'), []); e.append(q if not e or e[-1].dot(q) >= 0 else -q)
            for b, l in L.items(): V.setdefault((b, 'location'), []).append(l)
            U.append(max(s.uzanma.values()))
        act = bpy.data.actions.get(ad)
        if act: bpy.data.actions.remove(act)
        act = bpy.data.actions.new(ad); act.use_fake_user = True; cb = ata(s.arm, act); x = np.arange(n + 1, dtype=float)
        for (b, yol), v in V.items(): [egri_yaz(cb, 'pose.bones["%s"].%s' % (b, yol), i, x, c) for i, c in enumerate(np.array([w[:] for w in v]).T)]
        act.use_frame_range = True; act.frame_start, act.frame_end = 0, n; act.use_cyclic = T.dongu; act['kok'] = bool(kok and (T.hiz or any(a in T.k for a in ('kok_x', 'kok_y', 'kok_yaw')))); sc = bpy.context.scene; sc.render.fps = T.fps; sc.frame_start, sc.frame_end = 0, n; en, kare = max(U), int(np.argmax(U)); uz = [t for t, u in enumerate(U) if u > .992]
        print('%s: %d kare, bacak en cok %%%.1f uzuyor (kare %d)%s' % (ad, n, 100 * en, kare, '  <-- DIZ KILITLENIR, kareler %s: kalcayi ~%d mm indir, adimi kisalt ya da topugu erken kaldir' % (uz, 1000 * (en - .985) * s.bacak / .92) if uz else '')); return act

# ---------------------------------------------------------------- tablo yardimcilari
def gogse(R, p, yan, h):
    """Kok uzayindaki el yerini (disa, ileri, yukari) p pozunun gogus uzayina cevirir (dunya=0 icin: govde sarsilinca el de gider)."""
    R.uzanma, R.eluzan = {}, {}; _, Y, _, _ = R.kur(p); m = 1 if yan == 'L' else -1
    w = D(p['gyaw'], p['gyat'], p['gegim']).transposed() @ (Vector((m * h[0], -h[1], h[2])) - Y['UpperChest'] / R.s); return np.array((m * w.x, -w.y, w.z))
def el(T, yan, K):
    """K: {kare: (disa, ileri, yukari) | (yer, LIN|SERT)} -> ex ey ez."""
    for i, a in enumerate(('ex', 'ey', 'ez')): T.koy(a, {t: (float(v[0][i]), v[1]) if isinstance(v, tuple) and len(v) == 2 else float(v[i]) for t, v in K.items()}, yan=yan)
def dunya_ayak(T, yan, X, eks='x'):
    """Kok giderken ayagin DUNYADAKI yolu {kare: yer} -> 'ax' (eks='x', sola +) ya da 'ay' (eks='y', ileri +). Once kok_x / kok_y yazilmis olmali. Her kareye anahtar: basan ayak yerinde kalir."""
    t = np.arange(T.N + 1); q = egri(X, np.clip(t, min(X), max(X))) - T.al('kok_' + eks, t); T.koy('a' + eks, {int(i): (float(v if yan == 'L' or eks == 'y' else -v), LIN) for i, v in zip(t, q)}, yan=yan)
def dunya_el(R, T, yan, t, h):
    """O karede el KOK uzayindaki h (disa, ileri, yukari) yerinde olsun: gogus uzayindaki karsiligi. Govde kanallari yazildiktan sonra cagir (yerde yatan el, karni tutan el)."""
    return gogse(R, T.kare(t), yan, h)
def yere_koy(R, T, ilk, yat, pay=.004, yum=2, tur=5):
    """Dusen govde: deriyi her karede olcer, kalcayi (kz) duzeltir. ilk: ilk temas karesi, oncesine dokunmaz. ilk-yat: yalniz batmayi kaldirir. yat ve sonrasi: govde tam yere oturur (deri pay kadar ezilir). Kalca kalkinca diz de yer degistirir, bu yuzden birkac tur olcer. Eller sayilmaz; elleri bundan SONRA yaz."""
    vl = bpy.context.view_layer; ad = [g.name for g in R.o.vertex_groups]; kim = np.array([ad[max(v.groups, key=lambda g: g.weight).group] for v in R.o.data.vertices]); i = np.array([not k.startswith(('Hand', 'LowerArm', 'UpperArm', 'Thumb', 'Index', 'Middle', 'Ring', 'Little', 'Foot', 'Toes')) for k in kim]); kim = kim[i]; kz0 = T.al('kz', np.arange(T.N + 1)); top = np.zeros(T.N + 1); R._ik()
    for n in range(tur):
        e = np.zeros(T.N + 1); D_ = {}
        for t in range(ilk, T.N + 1):
            R.yaz(T.kare(t)); vl.update(); X = K1.al(R.o)[i][:, 2]; z = X.min() / R.s + pay; D_[t] = kim[int(X.argmin())]; e[t] = -z if t >= yat else max(0., -z)
        kal = float(np.abs(e).max()); top += e
        for _ in range(yum if n < 2 else 0): top[ilk:-1] = np.maximum(top[ilk:-1], np.convolve(top, (.25, .5, .25), 'same')[ilk:-1])
        top[:ilk] = np.interp(np.arange(ilk), (ilk - 3, ilk), (0, top[ilk])) if ilk > 3 else 0
        T.koy('kz', {int(t): (float(v), LIN) for t, v in enumerate(kz0 + top)})
        if n >= 2 and kal < .003: break
    print('yere_koy: %d tur, son turda kalan %.1f mm, duzeltme cm:' % (n + 1, 1000 * kal), {t: (round(100 * float(top[t]), 1), str(D_.get(t))) for t in range(max(0, ilk - 2), T.N + 1, 4)}); return T
def yatir(T, on, K):
    """on: 'g' gogus, 'k' kalca. K: {kare: (one, sola) | (one, sola, egim_one, egim_sola)} derece, KOK uzayinda. gegim/gyat donmus govdenin kendi eksenindedir: gyaw buyukken 'geri' yana gider; burada cevrilir. Once yaw yazilmis olmali."""
    t = np.arange(T.N + 1); f, l = (egri({k: (v[i] if len(v) == 2 else (v[i], v[2 + i])) for k, v in K.items()}, np.clip(t, min(K), max(K))) for i in (0, 1)); y = np.radians(T.al(on + 'yaw', t))
    T.koy(on + 'egim', {int(i): (float(a), LIN) for i, a in zip(t, f * np.cos(y) + l * np.sin(y))}).koy(on + 'yat', {int(i): (float(a), LIN) for i, a in zip(t, l * np.cos(y) - f * np.sin(y))})
def devir(T, on, K):
    """Buyuk acili yatma (olum, yuvarlanma). K: {kare: (bakis, one, sola) | (bakis, one, sola, (egim, egim, egim))} derece, KOK uzayinda; yaw, yat ve egimi birlikte yazar. 'yatir' 30 dereceye kadar iyidir, 60'ta 7, 90'da 20 derece sapar."""
    t = np.arange(T.N + 1); C = [egri({k: (v[i] if len(v) == 3 else (v[i], v[3][i])) for k, v in K.items()}, np.clip(t, min(K), max(K))) for i in range(3)]; e = None; O = {'yaw': {}, 'yat': {}, 'egim': {}}
    for i in t:
        b, f, l = (float(c[i]) for c in C); a = math.hypot(f, l); M = (Matrix.Rotation(r_(a), 3, Vector((f, l, 0)) / a) if a > 1e-6 else Matrix.Identity(3)) @ Matrix.Rotation(r_(b), 3, 'Z'); e = M.to_euler('XYZ', e) if e else M.to_euler('XYZ')
        for n, v in zip(('egim', 'yat', 'yaw'), e): O[n][int(i)] = (math.degrees(v), LIN)
    for n in O: T.koy(on + n, O[n])
def yatik(p, on):
    """yatir'in tersi: p pozunun (one, sola) yatmasi."""
    y = np.radians(p[on + 'yaw']); e, a = p[on + 'egim'], p[on + 'yat']; return float(e * np.cos(y) - a * np.sin(y)), float(e * np.sin(y) + a * np.cos(y))

# ---------------------------------------------------------------- action, slot, egri
def ata(arm, act):
    """Action'i slotuyla baglar; slot bossa hareket gorunmez. Channelbag doner (Blender 5'te action.fcurves yok)."""
    ad = arm.animation_data_create(); ad.action = act
    if ad.action_slot is None: ad.action_slot = act.slots[0] if len(act.slots) else act.slots.new('OBJECT', arm.name)
    return anim_utils.action_ensure_channelbag_for_slot(act, ad.action_slot)
def egri_yaz(cb, yol, i, x, y, tur='LINEAR'):
    fc = cb.fcurves.find(yol, index=i) or cb.fcurves.new(yol, index=i); fc.keyframe_points.clear(); x, y = np.asarray(x, float), np.asarray(y, float)
    if np.ptp(y) < 1e-7: x, y = x[[0, -1]], y[[0, -1]]                                            # kipirdamayan kanal: iki anahtar yeter
    fc.keyframe_points.add(len(x)); fc.keyframe_points.foreach_set('co', np.column_stack([x, y]).ravel()); n = {'CONSTANT': 0, 'LINEAR': 1, 'BEZIER': 2}[tur]; fc.keyframe_points.foreach_set('interpolation', np.full(len(x), n, np.int32)); fc.update(); return fc

# ---------------------------------------------------------------- denetim
def denetle(R, act, T, kok=False, el_adim=None, denge=()):
    """Sayisal denetim. Sayilar iyi cikinca hareket dogal demek DEGILDIR: seridi ac. (olculer, sorunlar) doner.
    kok: act kok hareketli mi. Yerinde klipte zemin T.hiz ile geri kayiyor sayilir. denge: agirlik merkezi ayaklarin ustunde olmasi gereken kareler ('denge_disi_mm' eksi = icinde).
    el_adim: el-govde bakisi kac karede bir; bos birakilirsa dongude 3, tek seferlik klipte 1 (hizli kolun girdigi an tek kare surer)."""
    el_adim = el_adim or (3 if T.dongu else 1)
    arm, o, k, N = R.arm, R.o, R.s, T.N; ata(arm, act); sc = bpy.context.scene; P = arm.pose.bones; B = [b for b in R.sira if arm.data.bones[b].use_deform]; S = []; O = {}
    ag = np.array([max(v.groups, key=lambda g: g.weight).group if v.groups else 0 for v in o.data.vertices]); ad = [g.name for g in o.vertex_groups]; kisi = np.array([ad[i] for i in ag]); el = {y: np.array([a.endswith(y) and a.startswith(('Hand', 'LowerArm.', 'Thumb', 'Index', 'Middle', 'Ring', 'Little')) for a in kisi]) for y in ('.L', '.R')}; go = np.array([a.startswith(('Hips', 'Spine', 'Chest', 'UpperChest', 'UpperLeg', 'Neck')) for a in kisi]); U = K1.ucgen(o); UG = U[go[U].all(1)]
    nok = {y: {'topuk': arm.data.bones['Foot' + y].matrix_local.inverted() @ Vector(((1 if y == '.L' else -1) * R.topuk.x, R.topuk.y, 0)), 'kok': arm.data.bones['Foot' + y].matrix_local.inverted() @ R.p0['Toes' + y]} for y in ('.L', '.R')}
    def icinde(bv, v):                                                                             # govde agi boyunda ve omuzda acik: 5 yonun 4'unde disariya cikmali, yoksa boyun deliginin ustundeki el 'icerde' sayilir
        n = 0
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, -1)): d = Vector(d); h = bv.ray_cast(v, d); n += h[0] is not None and h[1].dot(d) > 0
        return n >= 4
    H, M, Z, C, KY, bat, hav, dal, agir = [], [], [], {y: [] for y in nok}, [], [], [], [], {}
    from mathutils.bvhtree import BVHTree; ZK = []
    for t in range(N + 1):
        sc.frame_set(t); M.append([np.array(P[b].matrix.to_quaternion()) for b in B]); H.append([P[b].tail[:] for b in B]); KY.append(P['Root'].matrix.translation[:] if 'Root' in P else (0, 0, 0)); X = K1.al(o); Z.append(X[:, 2].min()); ZK.append(kisi[X[:, 2].argmin()])
        for y in nok: C[y].append({a: np.array(P['Foot' + y].matrix @ v) + (0 if kok else np.array((0, -T.hiz * k * t / T.fps, 0))) for a, v in nok[y].items()}); yer = T.yerde(y[1], t); q = X[np.array([a.startswith(('Foot', 'Toes')) and a.endswith(y) for a in kisi])][:, 2].min(); (hav.append((q, t, y)) if yer else None)
        if t % el_adim == 0:
            bv = BVHTree.FromPolygons(X.tolist(), UG.tolist())
            for y in el:
                for v in X[el[y]][::4]:
                    q, n, _, u = bv.find_nearest(Vector(v), .15)
                    if q is not None and (Vector(v) - q).dot(n) < 0 and n.dot((Vector(v) - q).normalized()) < -.5 and icinde(bv, Vector(v)): dal.append((u, t, y, tuple(round(float(c), 2) for c in v)))
        if t in denge:
            a, b, c = X[U[:, 0]], X[U[:, 1]], X[U[:, 2]]; w = np.einsum('ij,ij->i', a, np.cross(b, c)); m = ((a + b + c) / 4 * w[:, None]).sum(0) / w.sum(); ta = X[X[:, 2] < .03 * k]; agir[t] = float(max(ta[:, 0].min() - m[0], m[0] - ta[:, 0].max(), ta[:, 1].min() - m[1], m[1] - ta[:, 1].max()))
    H, M, KY = np.array(H), np.array(M), np.array(KY); Hy = H - KY[:, None]
    # ayak kaymasi: basili karede o an yere degen noktanin (topuk ya da parmak koku) zemine gore yolu
    kay = 0; ky_ = None
    for y in nok:
        eg = T.al('aeg' + y, np.arange(N + 1))
        for t in range(N):
            if T.yerde(y[1], t) and T.yerde(y[1], t + 1): a = 'topuk' if eg[t] > .5 or eg[t + 1] > .5 else 'kok'; u = np.linalg.norm((C[y][t + 1][a] - C[y][t][a])[:2]); kay, ky_ = (u, (t, y)) if u > kay else (kay, ky_)
    O['ayak_kayma_mm_kare'] = round(1000 * kay, 2); S += ['ayak kayiyor %.1f mm/kare, kare %s' % (1000 * kay, ky_)] if kay > .003 * k else []
    i = int(np.argmin(Z)); O['yere_batma_mm'] = round(-1000 * min(0, Z[i]), 1); S += ['yere %.0f mm batiyor, kare %d, %s' % (-1000 * Z[i], i, ZK[i])] if Z[i] < -.012 * k else []
    if hav: q = max(hav); O['basarken_bosluk_mm'] = round(1000 * q[0], 1); S += ['basmasi gereken ayak %.0f mm havada, kare %d%s' % (1000 * q[0], q[1], q[2])] if q[0] > .012 * k else []
    # eklem
    for ust, alt, yon in (('UpperLeg', 'LowerLeg', 'diz'), ('UpperArm', 'LowerArm', 'dirsek')):
        A = []
        for y in ('.L', '.R'):
            i, j = B.index(ust + y), B.index(alt + y)
            for t in range(N + 1): a, b = Quaternion(M[t][i]).to_matrix(), Quaternion(M[t][j]).to_matrix(); A.append((math.degrees(math.atan2(b.col[1].dot(a.col[2]), b.col[1].dot(a.col[1]))), t, y))
        O[yon + '_aci'] = (round(min(A)[0]), round(max(A)[0])); S += ['%s ters bukuluyor %.0f, kare %d%s' % (yon, *min(A))] if min(A)[0] < -1 else ['%s dumduz kilitli %.1f, kare %d%s' % (yon, *min(A))] if min(A)[0] < 2 else []; S += ['%s fazla kapaniyor %.0f, kare %d%s' % (yon, *max(A))] if max(A)[0] > 150 else []
    # bilek ve ayak bilegi: durusa gore bukulme ve kendi ekseninde burulma
    for a_, u_, bm, tm in (('Hand', 'LowerArm', 85, 105), ('Foot', 'LowerLeg', 85, 50)):
        A, W = [], []
        for y in ('.L', '.R'):
            i, j = B.index(u_ + y), B.index(a_ + y); r0 = R.R0[u_ + y].transposed() @ R.R0[a_ + y]
            for t in range(N + 1): q = (r0.transposed() @ Quaternion(M[t][i]).to_matrix().transposed() @ Quaternion(M[t][j]).to_matrix()).to_quaternion(); w = (2 * math.degrees(math.atan2(q.y, q.w)) + 180) % 360 - 180; A.append((2 * math.degrees(math.acos(min(1, math.hypot(q.w, q.y)))), t, y)); W.append((abs(w), t, y))
        ad_ = 'bilek' if a_ == 'Hand' else 'ayak_bilegi'; O[ad_ + '_buk_bur'] = (round(max(A)[0]), round(max(W)[0])); S += ['%s %.0f derece bukuk, kare %d%s' % (ad_, *max(A))] if max(A)[0] > bm else []; S += ['%s %.0f derece burulmus, kare %d%s%s' % (ad_, *max(W), ': yere isaretini ters cevir ya da dirsek yonunu degistir' if a_ == 'Hand' else '')] if max(W)[0] > tm else []
    # hiz sicramasi: ikinci fark, klibin en yuksek hizina orani
    h = np.linalg.norm(np.diff(Hy, axis=0), axis=2); ek = np.r_[Hy, Hy[1:2]] if T.dongu else Hy; iv = np.linalg.norm(np.diff(ek, 2, axis=0), axis=2); t, b = np.unravel_index(iv.argmax(), iv.shape); O['en_hizli_cm_kare'] = round(100 * h.max(), 1); O['en_sert_hiz_degisimi'] = (round(float(iv.max() / h.max()), 2), int(t + 1), B[b]); S += ['ani hiz sicramasi %.2f, kare %d %s' % O['en_sert_hiz_degisimi']] if T.dongu and iv.max() > .65 * h.max() else []
    if not T.dongu and iv.max() > 1.15 * h.max() and not any(abs(t + 1 - e) <= 1 for e in T.olay.values()): print('   BAK: kare %d %s hizi birden degisiyor (%.2f), orada olay yok; seritte bak' % (t + 1, B[b], iv.max() / h.max()))
    if T.dongu:                                                                                    # tek karelik titreme: ikinci fark iki yanindaki kareleri asiyor mu (yavas kemikte de yakalar)
        g = iv - np.maximum(np.roll(iv, 2, 0), np.roll(iv, -2, 0)); g = g / (np.linalg.norm(np.ptp(Hy, axis=0), axis=1) + .02 * k); t, b = np.unravel_index(g.argmax(), g.shape); O['titreme'] = (round(float(g.max()), 2), int(t + 1) % N, B[b]); S += ['tek karelik titreme %.2f, kare %d %s' % O['titreme']] if g.max() > .3 else []
    d = np.degrees(2 * np.arccos(np.clip(abs((M[1:] * M[:-1]).sum(2)), 0, 1))); t, b = np.unravel_index(d.argmax(), d.shape); O['en_cok_donus'] = (round(float(d.max())), int(t), B[b]); S += ['tek karede %.0f derece donus, kare %d %s' % (d.max(), t, B[b])] if d.max() > 60 else []
    if T.dongu:
        f = np.linalg.norm(Hy[N] - Hy[0], axis=1).max(); g = np.degrees(2 * np.arccos(np.clip(abs((M[N] * M[0]).sum(1)), 0, 1))).max(); O['dongu_mm_derece'] = (round(1000 * f, 3), round(float(g), 3)); q = iv[N - 1].max() / max(iv.max(), 1e-9); O['dikis_sertligi'] = round(float(q), 2); S += ['dongu kapanmiyor %.2f mm' % (1000 * f)] if f > .0005 else []
    R.dal = dal
    if dal: q = max(dal); O['el_govdeye_mm'] = round(1000 * q[0]); S += ['el govdeye %.0f mm giriyor, kare %d%s, yer %s' % (1000 * q[0], *q[1:])] if q[0] > .01 * k else []
    if agir: t = max(agir, key=agir.get); O['denge_disi_mm'] = round(1000 * agir[t]); S += ['agirlik merkezi ayaklarin %.0f mm disinda, kare %d' % (1000 * agir[t], t)] if agir[t] > 0 else []
    if T.basan and T.dongu: B_ = [sum(T.yerde(y, t) for y in 'LR') for t in range(N)]; O['havada_kare'] = B_.count(0); O['cift_basma_kare'] = B_.count(2)     # iki uc da sayilir: 4 kare suren basma 5 gorunur
    kz = np.array(H)[:, B.index('UpperLeg.L')] * 0; hp = [h_[B.index('Hips')][2] for h_ in Hy]; O['kalca_inis_cikis_cm'] = round(100 * float(np.ptp(hp)), 1)
    print('DENETIM %s: %s\n   %s' % (act.name, json.dumps(O, ensure_ascii=False, default=float), 'SORUN YOK' if not S else 'SORUN: ' + ' | '.join(S)), flush=True); return O, S

# ---------------------------------------------------------------- ikincil hareket
def kemik_zinciri(R, ad, ust, noktalar):
    """Sac orgusu, kemer ucu, kuyruk: birbirine bagli kemikler. noktalar: n+1 yer (armature uzayi, durus). Klipleri pisirmeden once cagir."""
    arm = R.arm; vl = bpy.context.view_layer; [x.select_set(False) for x in vl.objects]; arm.select_set(True); vl.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); e = arm.data.edit_bones; u = e[ust]; A = []
    for i in range(len(noktalar) - 1): b = e.new('%s%d' % (ad, i + 1)); b.head, b.tail = noktalar[i], noktalar[i + 1]; b.align_roll(Vector((0, 1, 0))); b.parent = u; b.use_connect = i > 0; u = b; A.append(b.name)
    bpy.ops.object.mode_set(mode='OBJECT'); R.B = arm.data.bones; return A
def boru(R, zincir, r0, r1, ad, kose=8, ara=3):
    """Zincire basit uc dogru incelen boru ag (deneme icin; gercek sac/kayis agini blendwright:rig ile giydir)."""
    B = [R.arm.data.bones[z] for z in zincir]; V, F, W = [], [], []; n = len(B) * ara
    for j in range(n + 1):
        i = min(j // ara, len(B) - 1); u = j / ara - i; b = B[i]; c = b.head_local.lerp(b.tail_local, u); X, Z = b.matrix_local.col[0].to_3d(), b.matrix_local.col[2].to_3d(); r = r0 + (r1 - r0) * j / n
        for a in range(kose): w = 2 * math.pi * a / kose; V.append(c + (X * math.cos(w) + Z * math.sin(w)) * r)
        W.append((i, .5 + u if u < .5 else 1., i - 1) if i and u < .5 else (i, 1., i))
        if j: k = (j - 1) * kose; F += [(k + a, k + (a + 1) % kose, k + kose + (a + 1) % kose, k + kose + a) for a in range(kose)]
    F += [tuple(range(kose))[::-1], tuple(range(n * kose, (n + 1) * kose))]; m = bpy.data.meshes.new(ad); m.from_pydata(V, [], F); m.shade_smooth(); o = bpy.data.objects.new(ad, m); bpy.context.scene.collection.objects.link(o); w = np.zeros((len(V), len(B)))
    for j, (i, a, i2) in enumerate(W): w[j * kose:(j + 1) * kose, i] += a; w[j * kose:(j + 1) * kose, i2] += 1 - a
    K1.yaz(o, R.arm, list(zincir), w); o['renk'] = (.25, .8, .35, 1.); return o
def _kisa(a, b):
    v = np.cross(a, b); c = float(a @ b); K = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + K + K @ K / (1 + max(c, -.9999))
def yayla(R, act, T, zincir, hz=4., sonum=.7, tavan=45., agirlik=0., tur=None, alt=8, carpis=(), ruzgar=0., kok=False):
    """Zinciri govdenin arkasindan yay gibi surukler, her kareye yazar. hz: sertlik (6 sert, 3 gevsek). sonum: .5-.8; zincirde .5'in altina inme, kirbac olur.
    agirlik: 0-1 yercekimi payi (govde egilince de asagi sarkar). ruzgar: m/sn2, yerinde kosuda geriye. carpis: [(kemik, yaricap)] kapsul; uc govdeye girmesin. Dongude tur kadar on kosar. (tur farki derece, olculer) doner."""
    arm = R.arm; ata(arm, act); sc = bpy.context.scene; b = [arm.data.bones[z] for z in zincir]; u = b[0].parent; n = len(b); N = T.N; F = N if T.dongu else N + 1; tur = tur or (4 if sonum >= .4 else 8); L = [x.length for x in b]; rel = [np.array(((u if i == 0 else b[i - 1]).matrix_local.inverted() @ b[i].matrix_local)) for i in range(n)]
    PR, PK = [], []; KP = []
    for t in range(F):
        sc.frame_set(t); m = np.array(arm.pose.bones[u.name].matrix); PR.append(m[:3, :3]); PK.append(m[:3, 3]); KP.append([(np.array(arm.pose.bones[k].head), np.array(arm.pose.bones[k].tail), r) for k, r in carpis])
    PR, PK = np.array(PR), np.array(PK); dt = 1 / (T.fps * alt); v0 = np.array((0., -T.hiz * R.s, 0)) if T.dongu and kok else np.zeros(3); PK = PK - np.arange(F)[:, None] * v0 / T.fps
    w = 2 * np.pi * np.broadcast_to(np.asarray(hz, float), n); z = np.broadcast_to(np.asarray(sonum, float), n); lim = np.radians(np.broadcast_to(np.asarray(tavan, float), n)); x = np.zeros((n, 3)); v = np.zeros((n, 3)); g = np.array((0, ruzgar, -9.81 * agirlik))
    def adim(f0, f1, a):
        Rp = PR[f0] * (1 - a) + PR[f1] * a; q = np.linalg.svd(Rp); Rp = q[0] @ q[2]; h = PK[f0] * (1 - a) + PK[f1] * a + Rp @ rel[0][:3, 3]; C = []
        for i in range(n):
            Rt = Rp @ rel[i][:3, :3]; hd = h + Rt[:, 1] * L[i]; ac = w[i] ** 2 * (hd - x[i]) - 2 * z[i] * w[i] * v[i] + g; y = x[i] + (v[i] + ac * dt) * dt
            for (A, B_, r), (A2, B2, _) in zip(KP[f0], KP[f1]): A, B_ = A * (1 - a) + A2 * a, B_ * (1 - a) + B2 * a; e = B_ - A; s_ = np.clip((y - A) @ e / (e @ e), 0, 1); c = A + e * s_; q = y - c; l = np.linalg.norm(q); y = c + q / max(l, 1e-9) * r if l < r else y
            d = y - h; d /= np.linalg.norm(d); e = Rt[:, 1]; ang = np.arccos(np.clip(d @ e, -1, 1))
            if ang > lim[i]: q = d - e * (d @ e); q /= np.linalg.norm(q); d = e * np.cos(lim[i]) + q * np.sin(lim[i])
            y = h + d * L[i]; v[i] = (y - x[i]) / dt; x[i] = y; Rb = _kisa(e, d) @ Rt; C.append(Rb); Rp, h = Rb, y
        return C
    h = PK[0] + PR[0] @ rel[0][:3, 3]; Rp = PR[0]
    for i in range(n): Rp = Rp @ rel[i][:3, :3]; h = h + Rp[:, 1] * L[i]; x[i] = h
    if not T.dongu: [adim(0, 0, 0.) for _ in range(T.fps * alt * 2)]
    onc = fark = None
    for _ in range(tur + 1 if T.dongu else 1):
        cik = []
        for f in range(F):
            f0 = (f - 1) % F if T.dongu else max(f - 1, 0)
            for a in range(alt): C = adim(f0, f, (a + 1) / alt)
            cik.append(C)
        cik = np.array(cik); fark = None if onc is None else float(np.degrees(np.linalg.norm(cik - onc, axis=(2, 3)).max() / 2 ** .5)); onc = cik
    if T.dongu: cik = np.concatenate([cik, cik[:1]]); PR = np.concatenate([PR, PR[:1]])
    cb = ata(arm, act)
    for i, a in enumerate(zincir):
        arm.pose.bones[a].rotation_mode = 'QUATERNION'; e = []
        for f in range(N + 1): q = Matrix((rel[i][:3, :3].T @ (PR[f] if i == 0 else cik[f, i - 1]).T @ cik[f, i]).tolist()).to_quaternion(); e.append(q if not e or e[-1].dot(q) >= 0 else -q)
        [egri_yaz(cb, 'pose.bones["%s"].rotation_quaternion' % a, c, np.arange(N + 1), [q[c] for q in e]) for c in range(4)]
    yerel = np.degrees(np.array([[np.arccos(np.clip(((PR[f] if i == 0 else cik[f, i - 1]) @ rel[i][:3, 1]) @ cik[f, i][:, 1], -1, 1)) for i in range(n)] for f in range(N + 1)])); print('yay %s %s: tur farki %s, kemik basina en cok %s derece' % (act.name, zincir[0], None if fark is None else round(fark, 3), yerel.max(0).round())); return fark, yerel

# ---------------------------------------------------------------- cikis
def nla_diz(arm, eylemler):
    """Iz basina tek serit; FBX'teki klip adi serit adidir."""
    ad = arm.animation_data_create(); ad.action = None
    for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)
    for a in eylemler:
        a.use_fake_user = True; t = ad.nla_tracks.new(); t.name = a.name; s = t.strips.new(a.name, int(a.frame_range[0]), a); s.name = a.name
        if s.action_slot is None: s.action_slot = a.slots[0]
        s.extrapolation = 'NOTHING'; assert abs(s.frame_end - s.frame_start - (a.frame_range[1] - a.frame_range[0])) < .01, '%s: serit boyu yanlis, slotu denetle' % a.name
def fbx_klipler(yol, arm, O, eylemler, bilgi=None):
    """Her action ayri klip, tek FBX. Yanina <ad>.json: fps, dongu, kok (yatay ilerliyor mu), kare, hiz, olay (FBX dongu bayragi tasimaz, Unity tarafinda acilir). bilgi: {ad: Tablo}"""
    sc = bpy.context.scene; ad = arm.animation_data_create(); nla_diz(arm, eylemler); [setattr(b, 'matrix_basis', Matrix()) for b in arm.pose.bones]; sc.frame_set(0)
    [x.select_set(False) for x in sc.objects]; [(setattr(x, 'hide_viewport', False), x.hide_set(False), x.select_set(True)) for x in (arm, *O)]; bpy.context.view_layer.objects.active = arm
    for x in O: [x.data.color_attributes.remove(c) for c in list(x.data.color_attributes) if c.name == 'yan']
    bpy.ops.export_scene.fbx(filepath=yol, use_selection=True, object_types={'ARMATURE', 'MESH'}, apply_scale_options='FBX_SCALE_UNITS', axis_forward='-Z', axis_up='Y', use_armature_deform_only=True, add_leaf_bones=False, mesh_smooth_type='OFF', bake_anim=True, bake_anim_use_all_bones=True, bake_anim_use_nla_strips=True, bake_anim_use_all_actions=False, bake_anim_force_startend_keying=True, bake_anim_step=1., bake_anim_simplify_factor=0.)
    J = [dict(ad=a.name, dongu=bool(a.use_cyclic), kok=bool(a.get('kok', 0)), kare=int(a.frame_range[1] - a.frame_range[0]), fps=sc.render.fps, **({} if not bilgi or a.name not in bilgi else dict(hiz=round(bilgi[a.name].hiz * R_olcek(arm), 4), olay=[dict(ad=q, kare=float(k)) for q, k in bilgi[a.name].olay.items()]))) for a in eylemler]; json.dump({'fbx': os.path.basename(yol), 'klipler': J}, open(os.path.splitext(yol)[0] + '.json', 'w'), indent=1); print('fbx', yol, os.path.getsize(yol) // 1024, 'KB,', len(J), 'klip'); return J
def R_olcek(arm): return arm.data.bones['UpperLeg.L'].head_local.z / .93
def fbx_denetle(yol, arm, o, eylemler, adim=5, ek=()):
    """FBX'i geri alir; klip adi, sayisi, kare araligi ve her adim karede ag farkini (mm) olcer. ek: silah gibi oteki aglar. Sahneye yeni nesne ekler, en sonda cagir."""
    sc = bpy.context.scene; ad = arm.animation_data; [setattr(t, 'mute', True) for t in ad.nla_tracks]; A0 = {}
    for a in eylemler: ata(arm, a); A0[a.name] = {t: (sc.frame_set(t), [K1.al(x) for x in (o, *ek)])[1] for t in range(int(a.frame_range[0]), int(a.frame_range[1]) + 1, adim)}
    n0, a0 = set(bpy.data.objects), set(bpy.data.actions); bpy.ops.import_scene.fbx(filepath=yol); Y = [x for x in bpy.data.objects if x not in n0]; ar = next(x for x in Y if x.type == 'ARMATURE'); AG = [next(x for x in Y if x.type == 'MESH' and x.name.startswith(g.name)) for g in (o, *ek)]; AC = [x for x in bpy.data.actions if x not in a0]; S = []; L = []
    for t in list(ar.animation_data.nla_tracks) if ar.animation_data else []: t.mute = True
    for a in eylemler:
        e = [x for x in AC if re.sub(r'\.\d{3}$', '', x.name.split('|')[-1] if x.name.count('|') < 2 else x.name.split('|')[1]) == a.name]
        if len(e) != 1: S.append('%s klibi %d kez var' % (a.name, len(e))); continue
        e = e[0]; ata(ar, e); f0 = e.frame_range[0]; n = e.frame_range[1] - f0; q = 0
        for t, X in A0[a.name].items(): sc.frame_set(int(round(f0 + t))); q = max([q] + [1000 * np.linalg.norm(K1.al(g) @ np.array(g.matrix_world)[:3, :3].T + np.array(g.matrix_world)[:3, 3] - x, axis=1).max() for g, x in zip(AG, X)])
        L.append((a.name, int(round(n)), round(float(q), 3))); S += ['%s kare sayisi %g' % (a.name, n)] if abs(n - (a.frame_range[1] - a.frame_range[0])) > .01 else []; S += ['%s ag farki %.2f mm' % (a.name, q)] if q > .5 else []
    print('GERI OKUMA: %d klip (beklenen %d) | (ad, kare, en cok mm) %s | %s' % (len(AC), len(eylemler), L, 'SORUN YOK' if not S and len(AC) == len(eylemler) else 'SORUN: ' + ' | '.join(S))); return L, S

# ---------------------------------------------------------------- goruntu
RENK = {'.L': (.16, .42, .85, 1), '.R': (.9, .42, .12, 1), '': (.72, .68, .62, 1)}                # sol mavi, sag turuncu: seritte bacaklar karismasin
def boya(o):
    a = o.data.color_attributes.get('yan') or o.data.color_attributes.new('yan', 'FLOAT_COLOR', 'POINT'); ad = [g.name for g in o.vertex_groups]; C = []
    for v in o.data.vertices:
        if 'renk' in o: C += list(o['renk']); continue
        n = ad[max(v.groups, key=lambda g: g.weight).group] if v.groups else ''; C += RENK[n[-2:] if n[-2:] in RENK else '']
    a.data.foreach_set('color', C); o.data.color_attributes.active_color = a; o.data.color_attributes.render_color_index = list(o.data.color_attributes).index(a)
def zemin(cizgi=.5, en=2.5, boy=8.):
    """Yarim metrelik dama zemin: ileri de yana da ayak kaymasi gozle gorunsun."""
    if 'Zemin' in bpy.data.objects: return bpy.data.objects['Zemin']
    V, F, C = [], [], []; n = int(boy / cizgi); w = int(round(en / cizgi))
    for i in range(-n, n):
        for j in range(-w, w): k = len(V); y, x = i * cizgi, j * cizgi; V += [(x, y, -.004), (x + cizgi, y, -.004), (x + cizgi, y + cizgi, -.004), (x, y + cizgi, -.004)]; F.append((k, k + 1, k + 2, k + 3)); C += [(.10, .11, .13, 1) if (i + j) % 2 else (.17, .18, .21, 1)] * 4
    m = bpy.data.meshes.new('Zemin'); m.from_pydata(V, [], F); a = m.color_attributes.new('yan', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.array(C).ravel()); m.color_attributes.active_color = a; o = bpy.data.objects.new('Zemin', m); bpy.context.scene.collection.objects.link(o); return o
def sahne(px=(320, 320), ek=()):
    sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'; h = sc.display.shading; h.light = 'STUDIO'; h.color_type = 'VERTEX'; h.show_cavity = True; h.show_shadows = False; sc.display.render_aa = '5'; sc.render.resolution_x, sc.render.resolution_y = px; sc.render.resolution_percentage = 100; sc.view_settings.view_transform = 'Standard'
    sc.world = sc.world or bpy.data.worlds.new('w'); sc.world.color = (.05, .055, .065); r = sc.render; r.use_stamp = True; [setattr(r, a, False) for a in dir(r) if a.startswith('use_stamp_') and a not in ('use_stamp_labels',)]; r.use_stamp_labels = False; r.use_stamp_frame = True; r.use_stamp_note = True; r.stamp_font_size = max(12, px[1] // 18); r.stamp_background = (0, 0, 0, .6)
    if 'AnimKam' not in bpy.data.objects: c = bpy.data.cameras.new('AnimKam'); q = bpy.data.objects.new('AnimKam', c); sc.collection.objects.link(q); c.type = 'ORTHO'
    sc.camera = bpy.data.objects['AnimKam']; zemin()
def bak(yon, hedef, gen, uzak=6.):
    k = bpy.data.objects['AnimKam']; d = Vector(yon).normalized(); k.location = Vector(hedef) + d * uzak; k.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); k.data.ortho_scale = gen
YON = {'on': (0, -1, .06), 'yan': (1, 0, .04), 'yan_sag': (-1, 0, .04), 'arka': (0, 1, .1), 'ust': (0, -.02, 1), 'capraz': (.8, -1, .25)}
def serit(R, act, kareler, ad, yonler=('yan', 'on'), px=240, gen=2.05, z=.88, izle=True, ek=(), yol=()):
    """Kare seridi: her satir bir yon. izle: kamera kokle gider; 'Hips' verilirse kalcayla (dusen govde). yol: ['Hand.R'] kemik ucunun izini cizer. ad: tam dosya yolu (.png)."""
    sc = bpy.context.scene; ata(R.arm, act); O = (R.o, *ek); [boya(x) for x in O if not x.data.color_attributes.get('yan')]; sahne((px, px)); gec = []
    for x in sc.objects: x.hide_render = x.type == 'MESH' and x not in O and x.name != 'Zemin'
    for b in yol:
        P = []
        for t in range(int(act.frame_range[0]), int(act.frame_range[1]) + 1): sc.frame_set(t); P.append(R.arm.pose.bones[b].tail[:])
        for p in P: m = bpy.data.meshes.new('iz'); bm = __import__('bmesh').new(); __import__('bmesh').ops.create_icosphere(bm, subdivisions=1, radius=.012 * R.s, matrix=Matrix.Translation(p)); bm.to_mesh(m); bm.free(); a = m.color_attributes.new('yan', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', [.1, .9, .3, 1] * len(m.vertices)); q = bpy.data.objects.new('iz', m); sc.collection.objects.link(q); gec.append(q)
    T = []; gf = os.path.join(os.path.dirname(ad), '_gecici.png')
    for y in yonler:
        s = []
        for t in kareler:
            sc.frame_set(t); k = R.arm.pose.bones[izle if isinstance(izle, str) else 'Root'].matrix.translation if izle and 'Root' in R.arm.pose.bones else Vector(); bak(YON[y] if isinstance(y, str) else y, (k.x, k.y, z * R.s), gen * R.s); sc.render.stamp_note_text = act.name; sc.render.filepath = gf; bpy.ops.render.render(write_still=True); im = bpy.data.images.load(gf); s.append(np.array(im.pixels[:], np.float32).reshape(px, px, -1)[..., :3]); bpy.data.images.remove(im); os.remove(gf)
        T.append(np.hstack(s))
    T = np.vstack(T[::-1]); h, w = T.shape[:2]; im = bpy.data.images.new('s', w, h); im.pixels.foreach_set(np.dstack([T, np.ones((h, w), np.float32)]).ravel()); im.filepath_raw = ad; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im); [bpy.data.objects.remove(q) for q in gec]; print('serit', ad)
