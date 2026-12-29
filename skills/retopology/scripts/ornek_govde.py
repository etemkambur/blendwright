# Insan govdesi (kafasiz) Kol/bacak 10, yarim govde 8, parmak 4 kenar.
# blender -b --factory-startup -P ornek_govde.py -- <form.blend> <cikti klasoru> [--yalniz-ag]
# Form: examples/form.blend ('Form' nesnesi, 1,7 m, -Y'ye bakar, x=0 simetri)
# Baska govdede: isaret.json'daki eklem noktalarini kendi formundan ver; ZL, ZA, on_z, ar_z, TP ve ayak sayilari bu govdeye ozgu.
import bpy, sys, os, json, numpy as np
sys.dont_write_bytecode = True; Y = os.environ['BLENDWRIGHT_SKILLS'] + '/retopology/scripts' if os.environ.get('BLENDWRIGHT_SKILLS') else os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, Y); arg = sys.argv[sys.argv.index('--') + 1:]; W = os.path.abspath(arg[1]); os.makedirs(W, exist_ok=True)
from retopo import *
J = json.load(open(os.path.join(Y, 'ornek_govde_isaret.json'))); J = {k: np.array(v) for k, v in J.items()}
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(arg[0]), load_ui=False)
F = Form(bpy.data.objects['Form']); K = Kafes(); SH, E, Wr, HIP, KNE, ANK = (J[k] for k in ('SH', 'E', 'W', 'HIP', 'KNE', 'ANK'))
OX, OY, OZ = V3(1, 0, 0), V3(0, 1, 0), V3(0, 0, 1)
ara = lambda a, b, t: np.asarray(a) + t * (np.asarray(b) - np.asarray(a))
def isabet(p, d, geri=.4):                         # disaridan d yonunde bakinca ilk yuzey
    h = F.isin(np.asarray(p) - geri * bir(d), d); return h[0] if h else V3(p)
def yarim(z, y0, sapma=lambda t: 0., esit=.75):    # govde yarim kesiti: 0 on orta .. 8 arka orta
    R = []
    for k in range(65):
        a = math.pi * k / 64; d = V3(math.sin(a), -math.cos(a), 0); R.append(F.isin((0, y0, z + sapma(k / 64)), d)[0])
    R = np.array(R); L = np.insert(np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=1)), 0, 0); L /= L[-1]; u = np.linspace(0, 1, 65)
    out = [np.array([np.interp(esit * np.interp(i / 8, L, u) + (1 - esit) * i / 8, u, R[:, c]) for c in range(3)]) for i in range(9)]
    out[0][0] = out[8][0] = 0; return out
# ------------------------------------------------ govde
kas = min(F.isin((0.0005, y, .6), OZ)[0][2] for y in np.linspace(-.02, .05, 8)); print('KASIK z', round(kas, 3))
ZL = [(kas + .062, .070), (.945, .02), (1.0, .0), (1.05, 0), (1.10, 0), (1.155, 0), (1.21, 0), (1.268, 0)]; ZA = 1.318
SAT = []
for j, (z, y) in enumerate(ZL): SAT.append([K.n('g%d_%d' % (j, i), p) for i, p in enumerate(yarim(z, .005, lambda t, y=y: y * math.sin(math.pi * t)))])
# kol deligi: omuzu cevreleyen egik kesit. sira: 0 koltuk alti on, 1 alt, 2 arka, 5 ust arka, 6 ust, 7 ust on, 8-9 on
KA = bir(E - SH); alt_ = []                                                                      # koltuk alti: kol ile govde arasindaki boslugun tepesi
for x in np.arange(.17, .30, .005):
    for y in np.arange(-.03, .05, .01):
        if F.isin((x, y, 1.12), -OZ) is None or F.isin((x, y, 1.12), OZ, .5) is None: continue
        h = F.isin((x, y, 1.12), OZ, .5)
        if h[1][2] < -.2: alt_.append((h[0][2], *h[0]))
KAL = np.array(max(alt_)[1:]); TEP = isabet((SH[0] - .012, SH[1], 1.45), -OZ); print('KOLTUK', KAL.round(3), 'TEPE', TEP.round(3))
omc = (KAL + TEP) / 2; omn = bir(np.cross(OY, TEP - KAL)); omn = omn if omn[0] > 0 else -omn
OM = halka(F, omc, omn, KAL - omc, 10, 1, esit=.5, tavan=1.35)
if OM[3][1] < OM[8][1]: OM = [OM[(2 - i) % 10] for i in range(10)]
ra = len(SAT); alt = {3: OM[0], 4: OM[1], 5: OM[2]}
kol_on = [OM[0], OM[9], OM[8], OM[7]]; kol_ar = [OM[2], OM[3], OM[4], OM[5]]
on_z = [ZA - .005, 1.362, 1.405, 1.443]; ar_z = [ZA, 1.372, 1.425, 1.475]
for r in range(4):
    a = isabet((0, 0, on_z[r]), OY); b = isabet((0, 0, ar_z[r]), -OY); s = []
    for i in range(3): p = ara(a, kol_on[r], i / 3); q = isabet(p, OY); q[0] = 0 if i == 0 else q[0]; s.append(K.n('g%d_%d' % (ra + r, i), q))
    s.append(K.n('g%d_3' % (ra + r), kol_on[r]))
    s.append(K.n('g%d_4' % (ra + r), OM[1] if r == 0 else OM[6]) if r in (0, 3) else None)
    s.append(K.n('g%d_5' % (ra + r), kol_ar[r]))
    for i in range(1, 4): p = ara(kol_ar[r], b, i / 3); q = isabet(p, -OY); q[0] = 0 if i == 3 else q[0]; s.append(K.n('g%d_%d' % (ra + r, 5 + i), q))
    SAT.append(s)
def boyun(c, n): H = halka(F, c, n, -OY, 16, 0, esit=.6); H = H if H[4][0] > 0 else [H[-i % 16] for i in range(16)]; H = H[:9]; H[0][0] = H[8][0] = 0; return H
B0 = boyun((0, .012, 1.522), (0, -.42, 1)); UST = [K.p(i) for i in SAT[-1]]
def egik(t):
    s = []
    for i in range(9):
        p = ara(UST[i], B0[i], t); d = bir(ara(V3(0, 1, -.6) if i < 4 else (V3(0, 0, -1) if i == 4 else V3(0, -1, -.6)), V3(0, 0, -1), .35 * (1 - abs(i - 4) / 4))); q = isabet(p, d, .12); q[0] = 0 if i in (0, 8) else q[0]; s.append(q)
    return s
for j, H in enumerate([egik(.36), egik(.70), B0, boyun((0, .008, 1.550), (0, -.30, 1)), boyun((0, .004, 1.577), (0, -.18, 1)), boyun((0, 0, 1.597), (0, -.08, 1))]):
    SAT.append([K.n('g%d_%d' % (ra + 4 + j, i), p) for i, p in enumerate(H)])
for r in range(len(SAT) - 1):
    for i in range(8):
        if ra <= r < ra + 3 and i in (3, 4): continue
        K.yuz(SAT[r][i], SAT[r][i + 1], SAT[r + 1][i + 1], SAT[r + 1][i])
# ------------------------------------------------ kol
G = lambda r, i: SAT[ra + r][i]
k0 = [G(0, 3), G(0, 4), G(0, 5), G(1, 5), G(2, 5), G(3, 5), G(3, 4), G(3, 3), G(2, 3), G(1, 3)]
KO = bir(Wr - E); el_yan = bir(J['el_yan']); el_n = bir(np.cross(KO, el_yan)); el_n = el_n if el_n[0] > 0 else -el_n   # el sirti disari
def kh(c, yon, ust, n=10, ui=6):                    # ust: ui numarali noktanin yonu; sira 0(on)->3.5(arka): el_yan(-Y) tarafi 8-9
    H = halka(F, c, yon, ust, n, ui); return H if H[(ui + 2) % n] @ el_yan > H[(ui - 2) % n] @ el_yan else [H[(2 * ui - i) % n] for i in range(n)]
dis = lambda yon: bir(np.cross(np.cross(yon, V3(1, 0, .4)), yon)); koly = []
for t in (.30, .44, .58, .72, .85): koly.append(kh(ara(SH, E, t), ara(bir(V3(.8, 0, -.6)), KA, min(1, t * 2)), dis(KA)))
by = bir(KA + KO)
for off in (-.018, 0., .020): koly.append(kh(E + off * by, bir(ara(KA, KO, .5 + off * 12)), bir(dis(KA) + dis(KO))))
for t in (.17, .30, .45, .62, .80): koly.append(kh(ara(E, Wr, t), KO, bir(ara(dis(KO), el_n, max(0, (t - .2) / .7)))))
AV = bir((J['middle'][1] + J['ring'][1]) / 2 - Wr)
koly += [kh(ara(E, Wr, .95), KO, el_n), kh(Wr + .012 * AV, bir(KO + AV), el_n)]
KOL = K.boru(k0, koly, 'kol'); bil = KOL[-1]
# ------------------------------------------------ el: 4 5 6 7 8 sirt (serce->isaret), 9 0 1 2 3 avuc (isaret->serce)
PAR = ['pinky', 'ring', 'middle', 'index']; ks = [J[a][1] for a in PAR]; ks2 = [J[a][2] for a in PAR]; web = lambda i: ara(ks[i], ks2[i], .55)
yg = np.linalg.norm(ks[2] - ks[1]) / 2; ora = [web(0) - el_yan * yg * .8] + [(web(i) + web(i + 1)) / 2 for i in range(3)] + [web(3) + el_yan * yg * .8]
SI = [4, 5, 6, 7, 8]; AVU = [3, 2, 1, 0, 9]; bog = [None] * 10
for m, c in enumerate(ora):
    for ix, d in ((SI[m], -el_n), (AVU[m], el_n)): h = F.isin(c - .03 * d, d, .06); bog[ix] = h[0] if h else c - .008 * d
def elr(t):
    H = []
    for k in range(10): p = ara(K.p(bil[k]), bog[k], t); d = -el_n if k in SI else el_n; h = F.isin(p - .03 * d, d, .055) if k not in (8, 9) else None; H.append(h[0] if h else p)
    return H
ELR = K.boru(bil, [elr(.22), elr(.62)], 'el'); kn = [K.n('bog_%d' % i, p) for i, p in enumerate(bog)]
A, B = ELR[-1], kn; K.serit(A, B)
h1, h2 = ELR[1], ELR[2]; K.Y.remove((h1[8], h1[9], h2[9], h2[8]))               # basparmak deligi
def parmak(t0, N, eks, on, ust_ref, kosegen):
    H = []
    for c, y in eks: H.append(halka(F, c, y, kosegen, 4, 0, esit=0.))
    return H
def cevre(R, a, b): K.dik(*[r[a] for r in R], *[r[b] for r in reversed(R)])   # boru boyunca git, uctan don
def kose4(c, y, ust, yan):                            # t0 sirasi: sirt-a, sirt-b, avuc-b, avuc-a  (a -> b = -yan .. +yan)
    y = bir(y); R = []
    for su, sy in ((1, -1), (1, 1), (-1, 1), (-1, -1)):
        d = su * bir(ust) + sy * bir(yan); h = F.isin(c, d, .035); R.append(h[0] if h else c + .009 * bir(d))
    r = np.median([np.linalg.norm(p - c) for p in R]); return [c + bir(p - c) * min(np.linalg.norm(p - c), 1.25 * r) for p in R]
for m, ad in enumerate(PAR):
    p1, p2, p3, p4 = J[ad][1:]; d1, d2, d3 = bir(p2 - p1), bir(p3 - p2), bir(p4 - p3); yan = bir(el_yan - (el_yan @ d2) * d2); us = lambda d: bir(np.cross(np.cross(d, el_n), d))
    q = [(ara(p1, p2, .86), d1), (p2 + .10 * (p3 - p2), d1 + d2), (ara(p2, p3, .55), d2), (ara(p2, p3, .97), d2 + d3), (ara(p3, p4, .45), d3), (ara(p3, p4, .98), d3)]
    H = [kose4(c, y, us(bir(y)), yan) for c, y in q]; t0 = [kn[SI[m]], kn[SI[m + 1]], kn[AVU[m + 1]], kn[AVU[m]]]; R = K.boru(t0, H, 'p_' + ad); K.yuz(*R[-1]); cevre(R, 0, 1)
q0, q1, q2, q3 = J['thumb']; d1, d2 = bir(q2 - q1), bir(q3 - q2); d0 = bir(q1 - q0)
AVo = AV; bu = bir(np.cross(d0, AVo)); bu = bu if bu @ el_n > 0 else -bu          # basparmak: bilek tarafi / parmak tarafi x sirt / avuc
byn = lambda d: bir(AVo - (AVo @ d) * d)
q = [(ara(q0, q1, .72), d0), (q1, d0 + d1), (ara(q1, q2, .5), d1), (ara(q1, q2, .97), d1 + d2), (ara(q2, q3, .5), d2), (ara(q2, q3, 1.0), d2)]
H = [kose4(c, y, bu, -byn(bir(y))) for c, y in q]     # sirt-parmak, sirt-bilek, avuc-bilek, avuc-parmak
R = K.boru([h2[8], h1[8], h1[9], h2[9]], H, 'bas'); K.yuz(*R[-1]); cevre(R, 0, 1)
K.dik(bil[4], h1[4], h2[4], kn[4]); K.dik(kn[8], h2[8]); K.dik(h1[8], bil[8])          # el sirti / avuc
# ------------------------------------------------ bacak: 0 on ic .. 4 dis .. 8 arka ic, 9 ic
kc = K.n('kasik', (0, .022, kas)); b0 = SAT[0] + [kc]; UY = bir(KNE - HIP); BA = bir(ANK - KNE); bh = []
def bk(c, yon, y=OX): H = halka(F, c, yon, y, 10, 4); return H if H[2][1] < H[6][1] else [H[(8 - i) % 10] for i in range(10)]
for t, eg in ((.36, .30), (.45, .16), (.55, .06), (.66, 0), (.77, 0), (.87, 0)): bh.append(bk(ara(HIP, KNE, t), bir(UY + V3(eg, 0, 0)), OX))
for of in (-.022, .012, .046): bh.append(bk(KNE + of * -OZ, UY + BA))
for t in (.22, .34, .47, .61, .75, .88): bh.append(bk(ara(KNE, ANK, t), BA))
BAC = K.boru(b0, bh, 'bac')
A0 = V3(ANK[0], ANK[1], 0); ac = math.radians(8); AF = V3(math.sin(ac), -math.cos(ac), 0); AS = V3(math.cos(ac), math.sin(ac), 0); ay = lambda f, s, z: A0 + f * AF + s * AS + V3(0, 0, z)
bilk = bk(ay(.004, 0, .088), bir(V3(0, -.40, -1)), AS); B1 = K.boru(BAC[-1], [bilk], 'ayb')[-1]
TI = [9, 0, 1, 2, 3, 4]; TA = [None] * 10          # taban halkasi
for m, ix in enumerate(TI): TA[ix] = ay(.030, (-.030, -.022, -.008, .008, .022, .032)[m], .0015)
for ix, a in zip((5, 6, 7, 8), (35, 72, 108, 145)): d = math.cos(math.radians(a)) * AS - math.sin(math.radians(a)) * AF; h = F.isin(ay(-.026, 0, .020), d); TA[ix] = h[0]
tb = [K.n('tab_%d' % i, p) for i, p in enumerate(TA)]
for k in (4, 5, 6, 7, 8): K.yuz(B1[k], B1[(k + 1) % 10], tb[(k + 1) % 10], tb[k])
f = [tb[i] for i in TI]; b = [None, tb[8], tb[7], tb[6], tb[5]]
for a_, b_, c_, d_ in ((f[0], f[1], b[2], b[1]), (f[1], f[2], b[3], b[2]), (f[2], f[3], b[4], b[3]), (f[3], f[4], f[5], b[4])): K.yuz(a_, b_, c_, d_)
TP = [(-.039, .124, .082, .0200, .0180), (-.009, .133, .068, .0150, .0135), (.015, .131, .061, .0145, .0130), (.037, .125, .053, .0140, .0125), (.057, .115, .044, .0135, .0120)]
def ayr(fw, sy, zc=.5):                               # ayak halkasi: ust 6 (ic->dis) + alt 6 (dis->ic)
    U = []; D = []
    for s_ in sy: h = F.isin(ay(fw, s_, .2), -OZ); z = h[0][2]; U.append(ay(fw, s_, z)); g = F.isin(ay(fw, s_, -.05), OZ); D.append(ay(fw, s_, g[0][2]))
    return U + D[::-1]
sn = lambda i_, d_: [ara(i_, d_, x) for x in (.03, .22, .41, .60, .79, .97)]
bb = [B1[i] for i in TI] + [tb[i] for i in reversed(TI)]
kr = [TP[0][0] - .014] + [(TP[i][0] + TP[i + 1][0]) / 2 for i in range(4)] + [TP[4][0] + .007]; kr[1] = -.0215
AY = K.boru(bb, [ayr(.058, sn(-.040, .046)), ayr(.092, sn(-.050, .062))], 'ay')
wf = [TP[0][1] + .012, TP[0][1] + .020, TP[1][1] + .016, TP[2][1] + .015, TP[3][1] + .013, TP[4][1] + .008]; U = []; D = []
for s_, fw in zip(kr, wf):
    for geri in np.arange(0, .06, .004):                 # parmak arasi bos olabilir: geriye giderek ilk dolu yeri bul
        h = F.isin(ay(fw - geri, s_, .2), -OZ); g = F.isin(ay(fw - geri, s_, -.05), OZ)
        if h and g and h[0][2] - g[0][2] > .012: break
    U.append(h[0]); D.append(g[0])
w_ = [K.n('aw_%d' % i, p) for i, p in enumerate(U + D[::-1])]; K.serit(AY[-1], w_)
for m, (s_, f0, L_, r0, r1) in enumerate(TP):
    t0 = [w_[m], w_[m + 1], w_[10 - m], w_[11 - m]]; H = []
    for fr, r, zc in ((.42, r0 * .96, r0), (.74, r1, r1), (1.0, r1 * .9, r1 * .95)):
        c = ay(f0 + L_ * fr, s_ * 1.02, zc); H.append(kose4(c, AF, OZ, AS))
    R = K.boru(t0, H, 'ap%d' % m); K.yuz(*R[-1]); cevre(R, 2, 3)
# ------------------------------------------------ dikisler (UV)
K.dik(*k0, k0[0]); K.dik(*[h[1] for h in KOL]); K.dik(*bil, bil[0]); K.dik(*b0, b0[0]); K.dik(*[h[9] for h in BAC], B1[9]); K.dik(*B1, B1[0])
K.dik(*[s[4] for s in SAT[:ra + 1]]); K.dik(*[s[4] for s in SAT[ra + 3:]]); 
K.dik(*[tb[i] for i in (4, 5, 6, 7, 8, 9)]); K.dik(B1[6], tb[6])                        # taban cevresi, topuk arkasi
for c in (6, 11): K.dik(tb[4] if c == 6 else tb[9], AY[1][c], AY[2][c], w_[c])
lod1 = K.nesne('Govde_LOD1'); lod0 = bol(lod1, 'Govde_LOD0')
dar = lambda p: p[2] < .05 and p[1] < -.075                      # ayak parmaklari bitisik: uzaga bakma
surumler(lod0, lod1, F, dar=dar, kirisik=lambda p: p[2] > 1.2 and p[0] < .3)   # koltuk alti; eli disarida tut
denetle(lod0, F, dar=dar, acik=True); denetle(lod1, F, dar=dar, acik=True)      # boyun agzi bilerek acik
if '--yalniz-ag' not in arg:
    from uv import *; from pisir import *
    ac(lod0); uv_denetle(lod0, resim=os.path.join(W, 'uv.png')); uv_tasi(lod0, lod1); uv_denetle(lod1); hepsi(lod0, F.o, W, 'Govde', uzak=lod1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(W, 'govde.blend'), copy=True)
