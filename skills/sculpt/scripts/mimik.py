# -*- coding: utf-8 -*-
"""mimik.py -- <girdi.blend> <cikti.blend> [isaret=<dosya.json>] [cene=18] [kapak=.017] [bagli=ad1,ad2]
Kodla kurulmus basa mimik anahtarlari (shape key) ekler. Birim: cene z=-1, tepe z=+1, yuz -Y. Sol = karakterin solu = +X.
Nokta numarasi kullanmaz: her yer isaret dosyasindaki noktalara gore hesaplanir. Isaret dosyasi yoksa mimik_isaret.py yuzden olcup yazar; elle duzeltilebilir.
Asil noktalar yerinden oynamaz ve sirasi degismez; yalniz agiz cizgisi yarilir, agiz ici ve disler eklenir.

Yuz(...)        yuzun haritalari
Yuz.poz(d)      {anahtar: deger} -> yer degistirme (dogrusal olmayan "dogru" sonuc); anahtarlar ve duzelticiler buradan cikar

EN: command line tool: adds expression shape keys to a head built in code.
    mimik.py -- <in.blend> <out.blend> [isaret=<landmarks.json>] [cene=18] [kapak=.017] [bagli=name1,name2]
isaret = landmark file (measured by mimik_isaret.py if missing), cene = jaw angle, kapak = eyelid, bagli = objects that follow the head.
"""
import sys, os, json, heapq, time
sys.dont_write_bytecode = True
import numpy as np

ss = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))      # a'da 0, b'de 1
tepe = lambda r2: np.clip(1 - r2, 0, None) ** 3                                               # 1 -> 0, r=1'de duzgun biter
def smax(a, b, k): h = np.clip(.5 + .5 * (a - b) / k, 0, 1); return b * (1 - h) + a * h + k * h * (1 - h)

TEMEL = ['goz_kirp', 'kas_ic_kaldir', 'kas_dis_kaldir', 'kas_cat', 'gulumse', 'kose_indir', 'burun_kiris', 'ust_dudak_kaldir', 'cene_ac', 'dudak_buz']
YARDIMCI = ['goz_ac', 'goz_kis', 'dudak_sik']                                                  # ifadeler icin gerekli uc ek anahtar
TEK = ['cene_ac']                                                                             # sagi solu olmayan
ARKIT = dict(goz_kirp='eyeBlink', kas_ic_kaldir='browInnerUp', kas_dis_kaldir='browOuterUp', kas_cat='browDown', gulumse='mouthSmile', kose_indir='mouthFrown', burun_kiris='noseSneer',
             ust_dudak_kaldir='mouthUpperUp', cene_ac='jawOpen', dudak_buz='mouthPucker', goz_ac='eyeWide', goz_kis='eyeSquint', dudak_sik='mouthPress')
def iki(**d): return {k2: x for k, x in d.items() for k2, x in ([(k, x)] if k in TEK or k[-2:] in ('_L', '_R') else [(k + '_L', x), (k + '_R', x)])}
IFADE = {
    'Gülümseme': iki(gulumse_L=1., gulumse_R=.93, goz_kis=.30, kas_dis_kaldir=.12),
    'Kızgın': iki(kas_cat=1., goz_kis=.55, burun_kiris=.30, dudak_sik=.75, kose_indir=.30),
    'Şaşkın': iki(kas_ic_kaldir=1., kas_dis_kaldir=1., goz_ac=1., cene_ac=.75, dudak_buz=.18),
    'Üzgün': iki(kas_ic_kaldir=1., kas_cat=.25, kose_indir=1., goz_kirp=.18, goz_kis=.15, dudak_sik=.15),
    'İğrenme': iki(burun_kiris=1., ust_dudak_kaldir_L=.75, ust_dudak_kaldir_R=.45, kas_cat=.55, goz_kis=.70, kose_indir=.45),
    'Göz kırpma': iki(goz_kirp_L=1., gulumse_L=.55, goz_kis_L=.0, kas_cat_L=.15, kas_dis_kaldir_R=.25, gulumse_R=.12),
}

# ---------------------------------------------------------------- izgara
class Izgara:
    """x-z duzleminde yukseklik alani"""
    def __init__(s, x0, x1, z0, z1, e): s.x0, s.z0, s.e = x0, z0, e; s.nx, s.nz = int(round((x1 - x0) / e)) + 1, int(round((z1 - z0) / e)) + 1; s.X, s.Z = np.meshgrid(x0 + np.arange(s.nx) * e, z0 + np.arange(s.nz) * e, indexing='ij')
    def oku(s, A, x, z):
        a, b = np.clip((x - s.x0) / s.e, 0, s.nx - 1.001), np.clip((z - s.z0) / s.e, 0, s.nz - 1.001); i, j = a.astype(int), b.astype(int); u, w = a - i, b - j
        return A[i, j] * (1 - u) * (1 - w) + A[i + 1, j] * u * (1 - w) + A[i, j + 1] * (1 - u) * w + A[i + 1, j + 1] * u * w
    def okuB(s, A, x, z):
        """kup B-egrisiyle okuma: egimi de surekli (deri kayarken basamak birakmaz)"""
        a, b = np.clip((x - s.x0) / s.e, 1, s.nx - 3), np.clip((z - s.z0) / s.e, 1, s.nz - 3); i, j = np.minimum(a.astype(int), s.nx - 3), np.minimum(b.astype(int), s.nz - 3); f = lambda t: ((1 - t) ** 3 / 6, (3 * t ** 3 - 6 * t * t + 4) / 6, (-3 * t ** 3 + 3 * t * t + 3 * t + 1) / 6, t ** 3 / 6); U, W = f(a - i), f(b - j)
        return sum(U[p] * W[r] * A[i + p - 1, j + r - 1] for p in range(4) for r in range(4))
    def enb(s, x, z, q):
        """hucredeki en ondeki deger; bos hucre -inf"""
        i, j = np.rint((x - s.x0) / s.e).astype(int), np.rint((z - s.z0) / s.e).astype(int); m = (i >= 0) & (i < s.nx) & (j >= 0) & (j < s.nz); A = np.full((s.nx, s.nz), -np.inf); np.maximum.at(A, (i[m], j[m]), q[m]); return A
    def bulan(s, A, sig):
        """bos hucreleri atlayan Gauss suzgeci"""
        r = int(3 * sig / s.e) + 1; k = np.exp(-.5 * (np.arange(-r, r + 1) * s.e / sig) ** 2); w = np.isfinite(A).astype(float); B = np.where(w > 0, A, 0)
        def f(M):
            for ax in (0, 1): M = np.apply_along_axis(np.convolve, ax, M, k, 'same')
            return M
        return f(B) / np.maximum(f(w), 1e-9)
    def zar(s, A, m, tur=2500):
        """m icini cevresinden gerilen zarla doldurur (kaba -> ince)"""
        A = np.where(np.isfinite(A), A, 0.); A = np.where(m, A[~m].mean() if (~m).any() else 0, A)
        for _ in range(tur): B = A.copy(); B[1:-1, 1:-1] = (A[2:, 1:-1] + A[:-2, 1:-1] + A[1:-1, 2:] + A[1:-1, :-2]) / 4; A = np.where(m, B, A)
        return A

# ---------------------------------------------------------------- agiz cizgisini yarma
def komsu_kenar(l, s, yuz):
    """verilen yuzlerin yonlu kenarlari: (a, b, yuz)"""
    son = np.r_[s[1:], len(l)]; A, B, F = [], [], []
    n = son[yuz] - s[yuz]
    for k in np.unique(n):
        f = yuz[n == k]; I = s[f][:, None] + np.arange(k); q = l[I]; A.append(q.ravel()); B.append(np.roll(q, -1, 1).ravel()); F.append(np.repeat(f, k))
    return np.concatenate(A), np.concatenate(B), np.concatenate(F)
def agiz_yolu(v, l, s, I):
    """agiz cizgisinin dibinden gecen kenar yolu (sag koseden sol koseye, -x -> +x) ve ust/alt yuzler"""
    kR, kL, ou, oa = (np.array(I[k], float) for k in ('agiz_kose_R', 'agiz_kose_L', 'dudak_ust_orta', 'dudak_alt_orta')); zo = I['agiz_orta'][2]
    x0, c = (kL[0] + kR[0]) / 2, (kL[0] - kR[0]) / 2; zc = lambda x: np.where(x > x0, kL[2] + (zo - kL[2]) * tepe(((x - x0) / c) ** 2 * .6), kR[2] + (zo - kR[2]) * tepe(((x - x0) / c) ** 2 * .6))
    b = (v[:, 0] > kR[0] - .02) & (v[:, 0] < kL[0] + .02) & (np.abs(v[:, 2] - zc(v[:, 0])) < .035) & (v[:, 1] < min(kL[1], kR[1]) + .10) & (v[:, 1] > ou[1] - .02)
    yz = np.nonzero(np.logical_and.reduceat(b[l], s))[0]; a, e, f = komsu_kenar(l, s, yz)
    i = np.nonzero(b)[0]; bx = np.clip(((v[i, 0] - kR[0] + .02) / .003).astype(int), 0, None); enarka = np.full(bx.max() + 1, -np.inf); np.maximum.at(enarka, bx, v[i, 1]); der = np.zeros(len(v)); der[i] = enarka[bx] - v[i, 1]
    kom = {}
    for p, q in zip(a.tolist(), e.tolist()): kom.setdefault(p, []).append(q); kom.setdefault(q, []).append(p)
    var = np.array(list(kom)); bas, son = (int(var[np.argmin(((v[var] - k) ** 2 * [1, .3, 1]).sum(1))]) for k in (kR, kL))
    uz, once, K = {bas: 0.}, {}, [(0., bas)]
    while K:
        d, p = heapq.heappop(K)
        if p == son: break
        if d > uz[p]: continue
        for q in kom[p]:
            y = d + float(np.linalg.norm(v[p] - v[q])) * (1 + ((der[p] + der[q]) / .003) ** 2)
            if y < uz.get(q, 1e9): uz[q] = y; once[q] = p; heapq.heappush(K, (y, q))
    yol = [son]
    while yol[-1] != bas: yol.append(once[yol[-1]])
    yol = np.array(yol[::-1]); yk = set(zip(yol[:-1].tolist(), yol[1:].tolist())); ic = np.zeros(len(v), bool); ic[yol[1:-1]] = True
    fs = np.nonzero(np.bitwise_or.reduceat(ic[l], s))[0]; a, e, f = komsu_kenar(l, s, fs); yarim = {(p, q): g for p, q, g in zip(a.tolist(), e.tolist(), f.tolist())}; et = {}
    for (p, q), g in yarim.items():
        if (p, q) in yk: et[g] = 1
        elif (q, p) in yk: et[g] = -1
    yig = list(et)
    kf = {}
    for (p, q), g in yarim.items():
        if (p, q) in yk or (q, p) in yk: continue
        h = yarim.get((q, p))
        if h is not None: kf.setdefault(g, []).append(h)
    while yig:
        g = yig.pop()
        for h in kf.get(g, ()):
            if h not in et: et[h] = et[g]; yig.append(h)
    assert len(et) == len(fs), 'agiz cizgisi yarilamadi'; g = np.array(list(et)); t = np.array(list(et.values()))
    # yuz yonu: soldan saga giderken ustteki yuz solda kalir. Yuksekligi ters cikarsa isareti cevir
    son = np.r_[s[1:], len(l)]; nk = son[g] - s[g]; yz = v[yol, 2]; fx, fz = (np.add.reduceat(v[l, k], s)[g] / nk for k in (0, 2)); gr = fz - np.interp(fx, v[yol, 0], yz); ort = lambda m: gr[m].mean()      # cizgiye gore yukseklik: butun yuzlerden
    if ort(t > 0) < ort(t < 0): t = -t
    return yol, g, t
def yar(v, l, s, I):
    """alt dudak tarafina yeni nokta verir. Doner: v2, l2, kopya (yeni noktalarin asli), yol_ust, yol_alt, yan (+1 ust, -1 alt, 0 uzak)"""
    yol, g, t = agiz_yolu(v, l, s, I); n = len(v); es = np.full(n, -1); es[yol[1:-1]] = n + np.arange(len(yol) - 2); l2 = l.copy(); son = np.r_[s[1:], len(l)]; yan = np.zeros(n + len(yol) - 2, np.int8)
    for h, y in zip(g, t):
        k = np.arange(s[h], son[h]); q = l[k]
        if y < 0: l2[k] = np.where(es[q] >= 0, es[q], q)
        yan[l2[k]] = y
    yan[yol[0]] = yan[yol[-1]] = 0; v2 = np.vstack([v, v[yol[1:-1]]]); ya = yol.copy(); ya[1:-1] = es[yol[1:-1]]
    # etiketi oluk duvarina yay
    P = v2[yol]; b = (np.abs(v2[:, 2] - np.interp(v2[:, 0], P[:, 0], P[:, 2])) < .06) & (v2[:, 0] > P[0, 0] + .004) & (v2[:, 0] < P[-1, 0] - .004) & (v2[:, 1] < P[:, 1].max() + .02); yz = np.nonzero(np.logical_and.reduceat(b[l2], s))[0]; a, e, _ = komsu_kenar(l2, s, yz)
    for _ in range(900):
        k = 0
        for p, q in ((a, e), (e, a)): m = (yan[p] == 0) & (yan[q] != 0); yan[p[m]] = yan[q[m]]; k += m.sum()
        if not k: break
    b = (np.abs(v2[:, 2] - np.interp(v2[:, 0], P[:, 0], P[:, 2])) < .06) & ((np.abs(v2[:, 0] - P[0, 0] - .002) < .004) | (np.abs(v2[:, 0] - P[-1, 0] + .002) < .004)) & (v2[:, 0] > P[0, 0]) & (v2[:, 0] < P[-1, 0]) & (v2[:, 1] < P[:, 1].max() + .02); yz = np.nonzero(np.logical_and.reduceat(b[l2], s))[0]; a, e, _ = komsu_kenar(l2, s, yz)
    for _ in range(40):                                                                       # koselerin dibi: kisa ikinci yayilma
        for p, q in ((a, e), (e, a)): m = (yan[p] == 0) & (yan[q] != 0); yan[p[m]] = yan[q[m]]
    yan[yol[0]] = yan[yol[-1]] = 0; yan[np.abs(v2[:, 2] - np.interp(v2[:, 0], P[:, 0], P[:, 2])) > .035] = 0      # uzakta yukseklik isareti yeter
    return v2, l2, yol[1:-1], yol, ya, yan
def agiz_ici(v, yu, ya, I):
    """yarigin iki kenarindan iceri giden kese. Doner: noktalar, yuzler (mutlak numara), her noktanin (x, yan, sonme) bilgisi"""
    P = v[yu]; m = len(yu); x0, c = (P[0, 0] + P[-1, 0]) / 2, (P[-1, 0] - P[0, 0]) / 2; hal = np.r_[yu, ya[-2:0:-1]]; k = len(hal); y0 = P[:, 1].max(); w = np.sqrt(np.clip(1 - ((v[hal, 0] - x0) / c) ** 2, 0, 1)); sg = np.r_[np.ones(m), -np.ones(m - 2)]
    H = [(.002, .012, 1, 1), (.005, .035, .998, 1), (.009, .070, .99, 1), (.016, .105, .98, 1), (.045, .128, .95, 1), (.10, .135, .90, .95), (.17, .135, .82, .85), (.24, .115, .70, .65), (.30, .08, .52, .40), (.335, .04, .30, .15)]
    V, F, B = [], [], []; n = len(v); once = hal
    for j, (dy, h, a, so) in enumerate(H):
        x = x0 + (v[hal, 0] - x0) * a; V.append(np.c_[x, v[hal, 1] + dy, v[hal, 2] + sg * h * w ** .8]); B.append(np.c_[v[hal, 0], sg, np.full(k, so)]); yeni = n + j * k + np.arange(k); r = np.roll(np.arange(k), -1)
        F.append(np.c_[once, yeni, yeni[r], once[r]]); once = yeni
    V.append([[x0, y0 + .345, P[m // 2, 2]]]); B.append([[x0, 1, 0]]); u = n + len(H) * k; F3 = np.c_[once, np.full(k, u), np.roll(once, -1)]
    return np.vstack(V), np.vstack(F), F3, np.vstack(B)

# ---------------------------------------------------------------- yuz
class Yuz:
    def __init__(s, v, I, goz, yan=None, yol=None, cene=18., kapak=.017, l=None, gozad=None):
        """v: ten noktalari, I: isaretler, goz: goz nesnelerinin dunya noktalari, yan: dudak tarafi (yar), yol: agiz cizgisinin noktalari, l: yuzlerin nokta listesi, gozad: goz nesnelerinin adlari (l ve gozad verilirse halka kapak taninir)"""
        s.v, s.I, s.cene, s.kal = v, {k: np.array(x, float) if isinstance(x, list) else x for k, x in I.items()}, np.radians(cene), kapak; I = s.I; s.yan = np.zeros(len(v)) if yan is None else yan
        s.D = abs(I['goz_L'][0][0] + I['goz_L'][-1][0] - I['goz_R'][0][0] - I['goz_R'][-1][0]) / 2
        on = v[:, 1] < -.15; G = s.G = Izgara(-.95, .95, -1.3, 1.0, .01); A = G.enb(v[on, 0], v[on, 2], -v[on, 1]); s.Hs = G.bulan(A, .03)
        s.on = on; s.HK = {} if l is None else s._halka(l, goz, gozad); s.W = {**({} if len(s.HK) == 2 else s._goz_hazirla(goz)), **{t: s._halka_kenar(t) for t in s.HK}}; s._agiz_hazirla(yol)
    # -- goz
    def _goz_hazirla(s, goz):
        v, I = s.v, s.I; R = {}; GP = np.vstack(goz)
        for t, sg in (('L', 1), ('R', -1)):
            K = np.array(I['goz_' + t])                                   # ic kose, ust kenar..., dis kose, alt kenar...: ayri listeler
            ust, alt = np.array(I['kapak_ust_' + t]), np.array(I['kapak_alt_' + t]); xi, xd = sg * K[0][0], sg * K[-1][0]; zi, zd = K[0][2], K[-1][2]; zu, za = ust[:, 2].max(), alt[:, 2].min()
            g = Izgara(xi - .10, xd + .10, za - .16, zu + .17, .0025); X = sg * v[:, 0]; m = np.nonzero(s.on & (X > g.x0) & (X < xd + .10) & (v[:, 2] > g.z0) & (v[:, 2] < zu + .17))[0]; x, z, q = X[m], v[m, 2], -v[m, 1]
            E = g.enb(sg * GP[:, 0], GP[:, 2], -GP[:, 1]); 
            for _ in range(2): Y = np.full((g.nx + 2, g.nz + 2), -np.inf); Y[1:-1, 1:-1] = E; E = np.maximum.reduce([Y[a:a + g.nx, b:b + g.nz] for a in range(3) for b in range(3)])
            E = np.where(np.isfinite(E), E, -2.)
            # kapak cizgileri isaretten, sonra agdaki gercek basamaga cekilir
            xs = np.arange(xi - .020, xd + .0241, .002); eg = lambda P: np.interp(xs, np.r_[xi, sg * P[:, 0], xd], np.r_[zi, P[:, 2], zd]); U0, A0 = eg(ust[np.argsort(sg * ust[:, 0])]), eg(alt[np.argsort(sg * alt[:, 0])]); U1, A1 = U0.copy(), A0.copy(); bx = np.rint((x - xs[0]) / .002).astype(int); var = np.zeros(len(xs), bool)
            for i in range(len(xs)):
                j = np.nonzero(bx == i)[0]; zz, qq = z[j], q[j]; bu = 0
                for A, B, yon in ((U0, U1, 1), (A0, A1, -1)):
                    p = (yon * (zz - A[i]) > .010) & (yon * (zz - A[i]) < .020)
                    if p.sum() < 2: continue
                    r = (np.abs(zz - A[i]) < .012) & (qq < np.median(qq[p]) - .006)
                    if r.any(): B[i] = (zz[r] * yon).max() * yon; bu += 1
                var[i] = bu == 2 and U1[i] > A1[i]
            o = len(xs) // 2; i0 = o - np.argmin(np.r_[var[o::-1], False]) + 1; i1 = o + np.argmin(np.r_[var[o:], False]) - 1       # ortadan iki yana kesintisiz aciklik
            if var[o] and xs[i0] < xi + .02 and xs[i1] > xd - .02: xi, xd = float(xs[i0]) - .001, float(xs[i1]) + .001
            else: print('KAPAK: basamak bulunamadi, isaretler oldugu gibi kullaniliyor', t)
            ic = (xs > xi) & (xs < xd); orta = (U1 + A1) / 2; ii = np.nonzero(ic)[0]; orta = np.interp(xs, xs[ii], orta[ii]); ac = np.where(ic, np.maximum(U1 - A1, 0), 0); k = np.exp(-.5 * (np.arange(-6, 7) / 1.5) ** 2); k /= k.sum(); f = lambda M: np.convolve(np.pad(M, 6, 'edge'), k, 'valid'); orta, ac = f(orta), f(ac); U, Al = orta + ac / 2 + .0008 * ic, orta - ac / 2 - .0008 * ic
            # kapali kapagin yuzeyi: kaş altindan yanaga gerilen zar + goz kuresinin uzerinde sabit kalinlik
            Q = g.enb(x, z, q); Q = np.where(np.isfinite(Q), Q, np.nan); 
            Q = g.bulan(np.where(np.isnan(Q), -np.inf, Q), .003); e = lambda M, xx: np.interp(xx, xs, M)
            xo, yo = (xi + xd) / 2, (zu + za) / 2; ux = (g.X - xo) / ((xd - xi) / 2 + np.where(g.X > xo, .050, .020)); uz = np.where(g.Z > yo, (g.Z - yo) / (zu - yo + .062), (yo - g.Z) / (yo - za + .040)); ro = np.sqrt(ux ** 2 + uz ** 2); mas = ro < 1
            S = g.bulan(g.zar(Q, mas), .018); S = smax(S, np.where(E > -1, E + s.kal, -2), .022); S = g.bulan(S, .008); M = 1 - ss(ro, .66, 1.04)
            R[t] = dict(g=g, i=m, x=x, z=z, q=q, sg=sg, xs=xs, U=U, A=Al, S=S, M=M, E=E, Q=Q, Eb=g.bulan(np.where(E > -1, E, -np.inf), .004), xi=xi, xd=xd, zi=zi, zd=zd, ap=float(ac.max()), zu=zu, za=za, xo=xo, zo=yo)
        return R
    def _halka(s, l, goz, ad):
        """kapak ayri halka olarak kuruluysa (11-yuz/kemik/kapak.py) kenari agdan okur"""
        from mimik_kapak import halka_bul, Halka
        B = halka_bul(s.v, l); R = {}
        for t, b in B.items(): sg = 1 if t == 'L' else -1; R[t] = Halka(s.v, *b, {a.split('.')[0]: p for a, p in zip(ad, goz) if p[:, 0].mean() * sg > 0}, sg); print('KAPAK %s: halka, %d sutun %d satir, aciklik %.1f mm' % (t, b[1], b[2], R[t].apm * R[t].R * 115), flush=True)
        return R
    def _halka_kenar(s, t):
        """kapak kenarinin dunya x-z cizgisi: kas/yanak hareketinin siniri icin"""
        from mimik_kapak import NK
        h = s.HK[t]; sg = h.sg; K = s.v[h.bas + np.arange(h.N) * h.nt + NK] * [sg, 1, 1]; m = h.N // 2 + 1; U, A = K[:m], np.r_[K[:1], K[m:][::-1], K[m - 1:m]]; xi, xd = float(K[0, 0]), float(K[m - 1, 0]); xs = np.arange(xi - .020, xd + .0241, .002); e = lambda P: (lambda q: np.interp(xs, q[:, 0], q[:, 2]))(P[np.argsort(P[:, 0])]); u, a = e(U), e(A); ap = np.where((xs > xi) & (xs < xd), np.maximum(u - a, 0), 0); zu, za = float(U[:, 2].max()), float(A[:, 2].min())
        g = Izgara(xi - .10, xd + .10, za - .16, zu + .17, .0025); X = sg * s.v[:, 0]; i = np.nonzero(s.on & (X > g.x0) & (X < xd + .10) & (s.v[:, 2] > g.z0) & (s.v[:, 2] < zu + .17))[0]; return dict(g=g, i=i, x=X[i], z=s.v[i, 2], q=-s.v[i, 1], sg=sg, xs=xs, U=u, A=a, xi=xi, xd=xd, zi=float(K[0, 2]), zd=float(K[m - 1, 2]), ap=float(ap.max()), zu=zu, za=za, xo=(xi + xd) / 2, zo=(zu + za) / 2)
    def koru(s, x, z, t, en=.055):
        """kapak kenarinda 0, uzaginda 1: kas/yanak/burun hareketi goz acikligini surukleyemez"""
        w = s.W[t]; U, A = (np.interp(x, w['xs'], w[k]) for k in 'UA'); dx = np.maximum(np.maximum(w['xi'] - x, x - w['xd']), 0); dz = np.maximum(np.maximum(z - U, A - z), 0); return ss(np.hypot(dx * .8, dz), .004, en)
    def kapak(s, t, kirp=0., ac=0., alt=0.):
        """kapaklari tasir. kirp 0..1 kapanma, ac: ust kapak yukari, alt: alt kapak yukari (uzunluk). Doner: numara, dx, dy, dz"""
        if t in s.HK: i, R = s.HK[t].tasi(kirp, ac, alt); return i, *R.T
        w = s.W[t]; x, z, q, g = w['x'], w['z'], w['q'], w['g']; U, A = (np.interp(x, w['xs'], w[k]) for k in 'UA'); ap = np.maximum(U - A, 0); so = ss(ap / w['ap'], 0, .85)
        def kenar(U, A, ap, so, x):
            acz = ac * so * (1 - .92 * ss(x, w['xo'] + .02, w['xd'] - .025)); kap = A + .20 * ap; T_a = A + np.maximum(.20 * ap * kirp, np.minimum(alt * so, .55 * ap)); T_a = T_a - np.maximum(T_a - kap, 0) * kirp; T_u = np.maximum(U + (kap - U) * kirp + acz * (1 - kirp), T_a + .0008 * (ap > 0)); return T_a, T_u      # tam kapaninca iki kenar kap cizgisinde bulusur
        T_a, T_u = kenar(U, A, ap, so, x)
        Lu, La = .100, .085; du, da = z - U, A - z; fu = tepe((np.clip(du, 0, None) / Lu) ** 2 * 1.) ; fa = tepe((np.clip(da, 0, None) / La) ** 2)
        yan = tepe(np.clip(np.maximum(w['xi'] - x, x - w['xd']) / .05, 0, 1) ** 2)
        r = np.clip((z - A) / np.maximum(ap, 1e-6), 0, 1); ust, alt_ = du >= 0, da >= 0; ici = ~(ust | alt_); dz = np.where(ust, (T_u - U) * fu, np.where(alt_, (T_a - A) * fa, (T_a + r * (T_u - T_a)) - z)) * yan
        X = x * w['sg']; oE_ = lambda xx, zz: g.oku(w['Eb'], xx, zz); ref = np.where(ici, np.where(r > .5, U, A), z); zr = np.where(ici, np.where(r > .5, T_u, T_a), z + dz); q0 = np.where(ici, g.oku(w['Q'], x, ref), q)      # q0: on yuzun derinligi (aciklik icinde kapak kenarinin)
        def gerek(M0, yer):                                                                 # kenar yeni yerinde kureden payi kadar onde kalsin diye gereken itme; x boyunca hesaplanip duzlestirilir
            xs = w['xs']; U_, A_ = w['U'], w['A']; ap_ = np.maximum(U_ - A_, 0); so_ = ss(ap_ / w['ap'], 0, .85); Ta, Tu = yer(U_, A_, ap_, so_, xs); K, T = (U_, Tu) if M0 == 'U' else (A_, Ta); eK, eT = oE_(xs, K), oE_(xs, T); var = (eK > .02) & (eT > .02) & (ap_ > .004); pay = np.clip(g.oku(w['Q'], xs, K) - eK, .005, s.kal * .75)
            f = np.where(var, np.maximum(eT + pay - g.oku(w['Q'], xs, K) - s.oku(xs * w['sg'], T) + s.oku(xs * w['sg'], K), 0), 0) * np.clip(np.abs(T - K) / .006, 0, 1); f = np.maximum.reduce([np.roll(f, k_) for k_ in range(-3, 4)]); k_ = np.exp(-.5 * (np.arange(-30, 31) / 11.) ** 2); return np.interp(x, xs, np.convolve(np.pad(f, 30), k_ / k_.sum(), 'valid'))
        yeni = q0 + s.oku(X, zr) - s.oku(X, ref) + np.where(ust | (ici & (r > .5)), gerek('U', kenar) * tepe((np.clip(du, 0, None) / .10) ** 2), gerek('A', kenar) * tepe((np.clip(da, 0, None) / .10) ** 2)) * yan
        Mk = g.oku(w['M'], x, zr) * kirp; yeni = yeni * (1 - Mk) + g.oku(w['S'], x, zr) * Mk; yeni = yeni - .0022 * np.exp(-((zr - T_a) / .0050) ** 2) * ss(kirp, .85, 1) * so      # iki kapagin birlestigi yumusak oluk
        # aciklik ici: duvar kapak kenarindan baslar, taban hep kurenin arkasinda kalir
        e2 = g.oku(w['E'], x, z + dz); tb = np.minimum(q, np.where(e2 > -1, e2 - .010, q)); du_ = np.clip((q0 - q) / .020, 0, 1); yeni = np.where(ici, yeni * (1 - du_) + tb * du_ - (q0 - q) * du_ * (1 - du_) * 0, yeni)
        return w['i'], np.zeros(len(x)), -(yeni - q), dz
    # -- agiz
    def _agiz_hazirla(s, yol):
        I = s.I; P = np.array([I['agiz_kose_R'], I['agiz_orta'], I['agiz_kose_L']]) if yol is None else yol; s.P = P; s.x0, s.c = (P[0, 0] + P[-1, 0]) / 2, (P[-1, 0] - P[0, 0]) / 2
        s.zs = lambda x: np.interp(x, P[:, 0], np.convolve(np.pad(P[:, 2], 4, 'edge'), np.ones(9) / 9, 'valid') if len(P) > 20 else P[:, 2])
    def yarik(s, x, z, yan):
        """agiz cizgisine gore: d (isaretli yukseklik) ve J: yarikta +-sqrt(1-t^2), uzakta 0, koselerin disinda surekli"""
        d = z - s.zs(x); d = np.where(yan > 0, np.maximum(d, 1e-7), np.where(yan < 0, np.minimum(d, -1e-7), d)); w = ((x - s.x0) + 1j * d) / s.c; Z = w + np.sqrt(w - 1) * np.sqrt(w + 1); return d, -(1 / Z).imag
    # -- hepsi
    def oku(s, x, z): return s.G.okuB(s.Hs, x, z)
    def poz(s, K, v=None, yan=None, kapakli=True):
        """K: {anahtar: deger}. v verilmezse ten. Doner: yer degistirme (n,3)"""
        I, D = s.I, s.D; ten = v is None; v = s.v if ten else v; yan = s.yan if yan is None else yan; n = len(v); x, y, z = v.T; a = lambda k: K.get(k, 0.); dx, dz, q = np.zeros(n), np.zeros(n), np.zeros(n); on = ss(-y, .28, .48)
        d, J = s.yarik(x, z, yan); dh = z - s.zs(x)                                         # dh: isaretle kirpilmamis yukseklik; iki dudak ayni kuralla sikisir, birbirine girmez
        for t, sg in (('L', 1), ('R', -1)):
            k = lambda ad: a(ad + '_' + t)
            if not any(k(b) for b in TEMEL + YARDIMCI): continue
            X = sg * x; p = lambda ad: np.array(I[ad + '_' + t]) * [sg, 1, 1]; w = s.W[t]; kor = s.koru(X, z, t); yarim = ss(X, -.09 * D, .09 * D)
            B = lambda c, rx, rz, ux=None: tepe(np.where(X > c[0], (X - c[0]) / (ux or rx), (X - c[0]) / rx) ** 2 + ((z - c[2]) / rz) ** 2); g1 = lambda t_, si: np.exp(-(t_ / si) ** 2)
            ki, ko, kd, bk, ak = p('kas_ic'), p('kas_orta'), p('kas_dis'), p('burun_kanat'), p('agiz_kose'); ax, az, aq = np.zeros(n), np.zeros(n), np.zeros(n)
            kz = np.interp(X, [ki[0], ko[0], kd[0]], [ki[2], ko[2], kd[2]])                    # kasin yuksekligi
            alin = 0.
            if k('kas_ic_kaldir') or k('kas_dis_kaldir'): hz = ki[2] + .045 * np.clip(X / .35, 0, 1.2) ** 2; alin = sum(c_ * (.0042 * g1(z - hz - e_, .026) - .0042 * g1(z - hz - e_ - .038, .017)) for e_, c_ in ((.125, .8), (.205, 1.), (.285, .7)))      # alin cizgileri: iki anahtar ayni cizgileri paylasir
            u = k('kas_ic_kaldir')
            if u:
                b = B([ki[0] + .01, 0, ki[2] + .02], .20, .30, .26) * kor * yarim; az += u * .10 * D * b; ax += u * -.015 * D * b
                aq += u * yarim * kor * (1 - ss(X, .10, .32)) * alin
            u = k('kas_dis_kaldir')
            if u:
                b = B([(ko[0] + kd[0]) / 2, 0, max(ko[2], kd[2]) + .015], .24, .27, .22) * kor; az += u * .105 * D * b
                aq += u * kor * ss(X, .10, .32) * (1 - ss(X, .36, .52)) * alin
            u = k('kas_cat')
            if u:
                b = B([ki[0] + .02, 0, ki[2] + .01], .17, .20, .26) * yarim * (.30 + .70 * kor); az += -u * .095 * D * b; b2 = B([ki[0] + .05, 0, ki[2] + .03], .15, .17, .24) * ss(X, 0, .06); ax += -u * .045 * D * b2 * kor
                b3 = B([kd[0], 0, kd[2]], .17, .13) * kor; az += u * .02 * D * b3; aq += u * .010 * B([ki[0] + .015, 0, ki[2] - .010], .10, .075, .15) * kor * ss(X, 0, .04)           # kasin ic ucu one yigilir
                aq += -u * .0060 * g1(X - .042, .017) * tepe(((z - ki[2] - .035) / .11) ** 2); aq += -u * .0035 * g1(z - (I['burun_kok'][2] + .015), .020) * tepe((X / .10) ** 2)
            u = k('gulumse')
            if u:
                r = B(ak, .185, .185, .20); az += u * .115 * D * r; ax += u * .070 * D * r; el = np.array([(w['xo'] + w['xd']) / 2, 0, w['za'] - .205]); r = B(el, .21, .20, .20) * kor; az += u * .055 * D * r; aq += u * .021 * r
                aq += u * .004 * D * B([bk[0], 0, bk[2] + .02], .06, .07)
                k0, k1 = np.array([bk[0] + .012, bk[2] + .045]), np.array([ak[0] + .085, ak[2] + .035]); s_, e_ = s.kivrim(X, z, k0, k1, .034); boy = ss(s_, -.12, .38) * (1 - ss(s_, .55, 1.12)); aq += u * boy * (-.0062 * g1(e_ + .010, .026) + .0110 * ss(e_, -.022, .040) * (1 - ss(e_, .04, .17)))
                aq += -u * .0065 * g1(np.hypot(X - ak[0] - .022, z - ak[2]), .024)                         # kose cukuru
            u = k('kose_indir')
            if u:
                r = B([ak[0] + .005, 0, ak[2] - .01], .15, .15, .16); az += -u * .075 * D * r; ax += u * .015 * D * r; aq += u * .0035 * B([ak[0] + .035, 0, ak[2] - .085], .10, .09)
                aq += u * yarim * .010 * tepe((X / .13) ** 2 + ((z - I['cene_ucu'][2] - .02) / .11) ** 2); az += u * yarim * .016 * D * tepe((X / .16) ** 2 + ((d + .13) / .11) ** 2) * ss(-d, .02, .11)
            u = k('burun_kiris')
            if u:
                r = B([bk[0] - .01, 0, bk[2] + .03], .13, .17, .15) * kor * ss(X, .02, .11); az += u * .055 * D * r; ax += u * .018 * D * B(bk, .07, .07); aq += u * .010 * B([bk[0] + .055, 0, bk[2] + .13], .10, .11) * kor
                aq += u * kor * ss(X, .0, .02) * tepe(((X - .055) / .075) ** 2) * sum(.0045 * g1(z - zz - .35 * (X - .05), .014) - .0045 * g1(z - zz - .025 - .35 * (X - .05), .013) for zz in np.linspace(I['burun_kok'][2] - .02, I['burun_kok'][2] - .115, 3))
                k0, k1 = np.array([bk[0] + .012, bk[2] + .055]), np.array([ak[0] + .060, ak[2] + .06]); s_, e_ = s.kivrim(X, z, k0, k1, .030); aq += u * ss(s_, -.30, .15) * (1 - ss(s_, .40, 1.05)) * (-.0044 * g1(e_ + .008, .027) + .0078 * ss(e_, -.020, .036) * (1 - ss(e_, .04, .15)))
            u = k('ust_dudak_kaldir')
            if u:
                f = np.maximum(J, 0) * tepe(((X - .095) / .25) ** 2) * ss(X, -.10, .10) * 1.18; az += u * .078 * D * f; aq += u * .010 * f * tepe((d / .10) ** 2); r = B([bk[0] + .045, 0, bk[2] + .04], .11, .15) * kor; az += u * .028 * D * r; aq += u * .007 * r
            u = k('dudak_sik')
            if u: f = tepe((d / .13) ** 2) * tepe(((X - .03) / (s.c * 1.30)) ** 2) * yarim; az += -u * .33 * dh * f; aq += -u * .007 * tepe((d / .10) ** 2) * tepe((X / (s.c * 1.1)) ** 2) * yarim; aq += u * .006 * B([ak[0] + .03, 0, ak[2]], .05, .06)
            u = k('dudak_buz')
            if u:
                f = tepe((X / .46) ** 2 + (d / .27) ** 2) * ss(X, -.05, .05); ax += -u * .37 * X * f; f = tepe((X / .27) ** 2 + (d / .19) ** 2) * yarim; aq += u * .085 * D * f; az += u * .16 * dh * tepe((d / .16) ** 2) * tepe((X / .24) ** 2) * yarim
            u = k('goz_kis')
            if u: r = B([w['xo'] + .02, 0, w['za'] - .10], .19, .13) * kor; az += u * .030 * D * r; aq += u * .007 * r
            dx += sg * ax * on; dz += az * on; q += aq * on
        xi_, zi_ = x + dx, z + dz; m = (dx != 0) | (dz != 0); kay = np.zeros(n); kay[m] = s.oku(xi_[m], zi_[m]) - s.oku(x[m], z[m]); dy = -q - np.clip(kay, -.05, .05)     # deri alttaki bicimin ustunde kayar
        R = np.c_[dx, dy, dz]
        if ten and kapakli:
            for t in 'LR':
                kr, ac, al = a('goz_kirp_' + t), a('goz_ac_' + t), a('goz_kis_' + t) * .36 * s.W[t]['ap'] + a('gulumse_' + t) * .20 * s.W[t]['ap'] - a('goz_ac_' + t) * .02 * D
                ka = -a('kas_cat_' + t) * .028 * D
                if kr or ac or al: i, a1, a2, a3 = s.kapak(t, kr, ac * .043 * D, al); R[i] += np.c_[a1, a2, a3]
        u = a('cene_ac')
        if u: R += s.cene_don(v, u, d, J)
        return R
    def kivrim(s, X, z, k0, k1, bom):
        """k0'dan k1'e disa kavisli cizgi: boyunca yer 0..1 ve isaretli uzaklik (yanak tarafi +)"""
        T = k1 - k0; L = np.linalg.norm(T); T /= L; N = np.array([-T[1], T[0]]); N = N if N[0] > 0 else -N; a, b = X - k0[0], z - k0[1]; s_ = (a * T[0] + b * T[1]) / L; e = a * N[0] + b * N[1]; return s_, e - bom * np.sin(np.pi * np.clip(s_, 0, 1))
    def cene_agirlik(s, v, d, J):
        x, y, z = v.T; I = s.I; ca = I['cene_alti'][2]; r = np.abs(d) / s.c; W = .5 - .5 * np.sign(d) * (1 - np.exp(-np.arcsinh(r))) - .5 * J
        W = W * (1 - ss(y, I['cene_eklemi'][1] - .40, I['cene_eklemi'][1] - .03)); yb, ye = I['cene_ucu'][1] + .16, I['boyun_on'][1]; p = np.clip(y - yb, 0, ye - yb) + np.clip(ca - z, 0, 9); W = W * (1 - ss(-z, -ca - .16, -ca - .02) * ss(p, 0, ye - yb + .14))      # cene altindan boyna uzun yumusak gecis
        for t, sg in (('L', 1), ('R', -1)): W = W * s.koru(sg * x, z, t, .09)
        return W
    def cene_don(s, v, u, d, J, W=None, kose=False):
        e = np.array(s.I['cene_eklemi']); W = s.cene_agirlik(v, d, J) if W is None else W; b = s.cene * u; y, z = v[:, 1] - e[1], v[:, 2] - e[2]; A = b * W                   # agirlik aciyi olcekler: nokta yay cizer
        R = np.c_[np.zeros(len(v)), y * np.cos(A) - z * np.sin(A) - y, y * np.sin(A) + z * np.cos(A) - z]
        if kose or isinstance(d, np.ndarray):                                              # agiz koseleri iceri cekilir (deri ve kese birlikte)
            for k, sg in (('agiz_kose_L', 1), ('agiz_kose_R', -1)): c = s.I[k]; R[:, 0] -= sg * u * .035 * s.D * tepe(((v[:, 0] - c[0]) / .17) ** 2 + ((v[:, 2] - c[2]) / .20) ** 2) * (y < -.3)
        return R
    def ic_agirlik(s, B):
        """agiz kesesi: ustu sabit, alti ceneyle, dibi yari yolda"""
        t = np.sqrt(np.clip(1 - ((B[:, 0] - s.x0) / s.c) ** 2, 0, 1)); return .5 - .5 * B[:, 1] * t * B[:, 2]
def anahtarlar(): return [k + t for k in TEMEL + YARDIMCI for t in (('',) if k in TEK else ('_L', '_R'))]
DUZELT = {}                                                                                   # ad: (carpilan anahtarlar, bicim)
for _t in 'LR':
    DUZELT['ara_kirp_' + _t] = (('goz_kirp_' + _t,), '4*a*(1-a)')
    for _k in ('gulumse', 'goz_kis', 'goz_ac'): DUZELT['duz_kirp_%s_%s' % (_k, _t)] = (('goz_kirp_' + _t, _k + '_' + _t), 'a*b')
def fark(Y, ad, D0, f=None):
    """duzeltici: istenen - (dogrusal toplam). D0: anahtarlarin hazir farklari"""
    k, b = DUZELT[ad]; f = f or Y.poz
    if len(k) == 1: return f({k[0]: .5}) - .5 * D0[k[0]]
    return f({k[0]: 1., k[1]: 1.}) - D0[k[0]] - D0[k[1]]
def duz_deger(ad, K): k, b = DUZELT[ad]; a = K.get(k[0], 0.); return 4 * a * (1 - a) if len(k) == 1 else a * K.get(k[1], 0.)

if __name__ == '__main__' and '--' in sys.argv:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import mimik_kur; mimik_kur.calis(sys.argv[sys.argv.index('--') + 1:])
