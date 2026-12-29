# -*- coding: utf-8 -*-
"""Kusun pozlari. Butun donusler durus uzayinda verilir (bas -Y, yukari +Z); L: ebeveyne gore durus uzayindaki hareket. .R aynadan gelir.
isaret: kanat el + = yukari, sw + = arkaya, droop + = uc asagi; bas egim + = gaga asagi, don + = kusun soluna (+X)."""
import numpy as np, math
from mathutils import Matrix, Vector, Quaternion
import kus_tur as TR
from kus_tur import S, V3, bir, yumusak, sm
D_ = Matrix.Diagonal((-1, 1, 1, 1))
def rot(eks, der): return Matrix.Rotation(math.radians(der), 4, Vector(V3(eks)))
def dogru(u, v, der): return rot(bir(np.cross(u, v)), der)                    # u'yu v'ye dogru dondurur
def koy(arm, ad, R=None, t=(0, 0, 0)):
    """Kemigi basi etrafinda R kadar dondurur, t (H birimi) kaydirir. Donen: L"""
    b = arm.pose.bones[ad]; M = b.bone.matrix_local; h = M.translation; L = Matrix.Translation(h + Vector(V3(t) * S)) @ (R or Matrix()) @ Matrix.Translation(-h); b.matrix_basis = M.inverted() @ L @ M; return L
def yanli(arm, ad, R, yan, t=(0, 0, 0)):
    if yan < 0: R = D_ @ R @ D_; t = V3(t) * [-1, 1, 1]
    return koy(arm, ad + ('.L' if yan > 0 else '.R'), R, t)
def _eks(a, r=0.):
    e = 1e-3; p = TR.kanat_yer(a, r, 0.); A = bir(TR.kanat_yer(a + e, r, 0.) - p); N = TR.kanat_nor(a, r); return A, N, bir(TR.kanat_yer(a, r + e, 0.) - p)
def kanat(arm, ac=1., el=0., sw=0., tw=0., dir=0., bil=0., fan=None, ic=0., yan=(1, -1), dis=0.):
    """ac 0 kapali .. 1 acik. tw + = on kenar yukari. dir, bil: dirsek ve bilekte uc asagi. ic: dirsek ve bilekte uc arkaya. fan: tuy yelpazesi 0..1. dis: omuz disari (H).
    Kanat kalkinca ya da kirilinca yaprak yanaga girmesin diye omuz kendiliginden biraz disari kayar (kok zaten 15 mm gomulu).
    Kapali kanat govdenin egrisine yatik modellenir; acilirken bilek, dirsek ve tuyler ac oraninda duzlesir."""
    fan = ac if fan is None else fan; A, N, _ = _eks(0.); e, s = np.radians(el), np.radians(sw); A1 = V3(np.cos(e) * np.cos(s), np.sin(s), np.sin(e) * np.cos(s)); N1 = bir(V3(0, 0, 1) - A1 * A1[2]); f = lambda a, n: Matrix(np.stack([a, n, np.cross(a, n)], 1).tolist())
    R = rot(A1, -tw).to_3x3() @ f(A1, N1) @ f(A, bir(N - A * (A @ N))).transposed(); q = Quaternion().slerp(R.to_quaternion(), ac).to_matrix().to_4x4()
    for y in yan:
        yanli(arm, 'UpperArm', q, y, (dis + ac * (.075 * sm(el, 12, 50) + .028 * sm(dir, 5, 40) + .035 * sm(-tw, 2, 14) + .015 * sm(-el, 5, 35)), 0, ac * .02 * sm(el, 12, 50)))
        for k, a, d in (('LowerArm', .18, dir - 9 * ac), ('Hand', .34, bil - 12 * ac)): A, N, r = _eks(a); yanli(arm, k, dogru(A, -N, d) @ dogru(A, r, ic), y)
        for ad, a, r0, k, o, *_ in TR.TUY: A, N, r = _eks(a, r0); yanli(arm, ad, dogru(A, N, 20 * ac * sm(a, .05, .35)) @ dogru(A, r, (o - k) * fan), y)
def bas(arm, egim=0., don=0., yat=0., t=(0, 0, 0)):
    for k, p in (('Neck', .35), ('Head', .65)): koy(arm, k, rot((0, 0, 1), don * p) @ rot((0, 1, 0), yat * p) @ rot((1, 0, 0), egim * p), V3(t) * p)
def goz(arm, k):
    c, R, u, b, w = EKS()
    for y in (1, -1): yanli(arm, 'LidUp', dogru(w, b, TR.KAPAK['don'][0] * k), y); yanli(arm, 'LidLow', dogru(-w, b, TR.KAPAK['don'][1] * k), y)
def EKS(): from yuz import goz_eksen; return goz_eksen(TR.GOZ, S)
def gaga(arm, der): koy(arm, 'Jaw', dogru((0, -1, 0), (0, 0, -1), der))
def kuyruk(arm, kalk=0., yel=0.):
    koy(arm, 'Tail', dogru((0, 1, 0), (0, 0, 1), kalk)); [(yanli(arm, 'TailA', dogru((0, 1, 0), (1, 0, 0), 9 * yel), y), yanli(arm, 'TailB', dogru((0, 1, 0), (1, 0, 0), 18 * yel), y)) for y in (1, -1)]
def govde(arm, dz=0., egim=0., dy=0., gogus=0., dx=0., yat=0.):
    """egim + = one egilir, yat + = sola (+X) yatar. Donen: Hips hareketi (bacak bunu ister)"""
    L = koy(arm, 'Hips', rot((0, 1, 0), yat) @ rot((1, 0, 0), egim), (dx, dy, dz)); koy(arm, 'Chest', rot((1, 0, 0), gogus)); return L
def bacak(arm, H, d=(0, 0, 0), ayak=0., yan=1):
    """Iki kemikli cozum: ayak bilegi durustaki yerinden d kadar otede kalir, topuk eklemi arkaya bukulur. H: govde()'nin donusu. ayak + = parmak asagi."""
    m = V3(yan, 1, 1); K0, T0, F0 = TR.KALCA * m * S, TR.TOPUK * m * S, TR.AYAK * m * S; h = V3(H @ Vector(K0)); f = F0 + V3(d) * m * S; a, b = np.linalg.norm(T0 - K0), np.linalg.norm(F0 - T0); y = f - h; L = np.linalg.norm(y); y /= L; uz = max(0, L - .9995 * (a + b)); f = f - y * uz; L -= uz; g = V3(0, 1, 0); g = bir(g - y * (g @ y)); co = np.clip((a * a + L * L - b * b) / (2 * a * L), -1, 1); t = h + y * a * co + g * a * math.sqrt(1 - co * co)
    def hed(p0, u0, p, u): return Matrix.Translation(Vector(p)) @ Vector(u0 - p0).rotation_difference(Vector(u - p)).to_matrix().to_4x4() @ Matrix.Translation(-Vector(p0))
    ek = '.L' if yan > 0 else '.R'; D1 = hed(K0, T0, h, t); D2 = hed(T0, F0, t, f); D3 = Matrix.Translation(Vector(f)) @ rot((1, 0, 0), ayak) @ Matrix.Translation(-Vector(F0)); P = H
    for k, D in (('UpperLeg', D1), ('LowerLeg', D2), ('Foot', D3)): b_ = arm.pose.bones[k + ek]; M = b_.bone.matrix_local; b_.matrix_basis = M.inverted() @ P.inverted() @ D @ M; P = D
    return uz * 1000
def bacaklar(arm, H, d=(0, 0, 0), ayak=0.): return max(bacak(arm, H, d, ayak, y) for y in (1, -1))
BOS = dict(dz=0., eg=0., dy=0., gogus=0., dx=0., yat=0., ac=0., el=0., sw=0., tw=0., dir=0., bil=0., fan=0., ic=0., dis=0., beg=0., bdon=0., byat=0., by=0., bz=0., goz=0., gaga=0., kuy=0., yel=0., ly=0., lz=0., lay=0., ry=0., rz=0., ray=0., ky=0., kz=0.)
def uygula(arm, p):
    """Butun kusu tek sozlukten kurar (eksik deger 0). Boyle yazilan iki hareket 'karis' ile birbirine gecer: kalkis ve konma, cirpmaya boyle dikissiz baglanir.
    l.., r..: sol ve sag ayak (y, z kayma, aci). ky, kz: karakterin yer degistirmesi, Root kemiginde."""
    v = dict(BOS); assert not set(p) - set(v), set(p) - set(v); v.update(p); koy(arm, 'Root', None, (0, v['ky'], v['kz'])); H = govde(arm, v['dz'], v['eg'], v['dy'], v['gogus'], v['dx'], v['yat'])
    if v['ac'] > 1e-4 or v['dis']: kanat(arm, v['ac'], v['el'], v['sw'], v['tw'], v['dir'], v['bil'], v['fan'], v['ic'], dis=v['dis'])
    bas(arm, v['beg'], v['bdon'], v['byat'], (0, v['by'], v['bz'])); goz(arm, v['goz']); gaga(arm, v['gaga']); kuyruk(arm, v['kuy'], v['yel']); bacak(arm, H, (0, v['ly'], v['lz']), v['lay'], 1); bacak(arm, H, (0, v['ry'], v['rz']), v['ray'], -1)
def karis(a, b, w): return {k: (1 - w) * a.get(k, 0.) + w * b.get(k, 0.) for k in set(a) | set(b)}
def tablo(X, Y, N=None):
    """Anahtar tablosu -> f(kare). N: dongu boyu, dikissiz."""
    X, Y = np.asarray(X, float), np.asarray(Y, float)
    if N: X, Y = np.r_[X[-3:-1] - N, X, X[1:3] + N], np.r_[Y[-3:-1], Y, Y[1:3]]
    return lambda k: float(yumusak(np.array([k], float), X, Y)[0])
