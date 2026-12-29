# -*- coding: utf-8 -*-
"""Kodla yuz rig'i (TASLAK): cene, goz, kapak, kas, dudak, yanak kemikleri; agirlik, poz, olcum. rig.py ile ayni kurallar: -Y'ye bakar, solu .L, metre.
    arm = yuz_iskelet(I); ad, W = yuz_agirla(o, arm, I); POZ = yuz_pozlari(arm, I); S = yuz_sina(o, arm, POZ, I)
Agda sart: dudak yarigi acik (alt ve ust dudak ayri nokta), goz acikligi acik, goz kuresi ve dis ayri parca. Boyle bir ag yogun sculpt'tan kafa_ag.py ile kurulur.
I (isaret, metre): D goz bebekleri arasi; goz: c merkez, R yaricap, u/w/f kapak cercevesi (yan/yukari/on), xs, yu, yl kapak cizgisi (R kati, cerceve icinde); cene: mentese, uc; agiz: kose, orta;
   kas: [(x, z)] kas cizgisi; kas_ic, kas_dis, yanak, dudak_ust, dudak_alt: kemik yerleri; boyun: [alt, ust, tepe]; bolge: {ad: nokta numaralari} (kafa_ag'in bolgeleri)."""
import json, math, os, numpy as np, bpy
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from rig import V3, bir, sm, iskelet, yarim_kemik, nokta, komsu, ucgen, yuzeyden, yumusat, sinirla, aynala, yaz, denetle, sifirla, don, it, al
def yuz_iskelet(I, ad='Yuz'):
    """Neck, Head + yuz. Cene ve ust kapak ara kemiklidir (JawHalf, LidUpHalf): kapak 40 derece donerken goze batmasin, dudak kosesi cenenin yarisini alsin."""
    g, D = I['goz'], I['D']; c, R, f, w = g['c'], g['R'], g['f'], g['w']; o_ = V3(0, -1, 0); z = V3(0, 0, 1); m = lambda a: V3(0, *a[1:]); k = len(g['xs']) // 2; yon = lambda y: bir(math.sqrt(max(1 - y * y, .1)) * f + y * w)
    U, L = yon(g['yu'][k]), yon(g['yl'][k]); dik = lambda a, s: bir(s * (w - a * (a @ w))); b0, b1, b2 = I['boyun']; kis = .16 * D
    K = [('Neck', None, b0, b1, o_), ('Head', 'Neck', b1, b2, o_), ('Jaw', 'Head', I['cene']['mentese'], I['cene']['uc'], -z), ('LipUp', 'Head', I['dudak_ust'], I['dudak_ust'] + kis * o_, z), ('LipLow', 'Jaw', I['dudak_alt'], I['dudak_alt'] + kis * o_, z),
         ('Eye.L', 'Head', c, c + 1.3 * R * o_, z), ('LidUp.L', 'Head', c, c + 1.3 * R * U, dik(U, -1)), ('LidLow.L', 'Head', c, c + 1.3 * R * L, dik(L, 1)), ('BrowIn.L', 'Head', I['kas_ic'], I['kas_ic'] + kis * o_, z), ('BrowOut.L', 'Head', I['kas_dis'], I['kas_dis'] + kis * o_, z),
         ('MouthCorner.L', 'Head', I['agiz']['kose'], I['agiz']['kose'] + kis * o_, z), ('Cheek.L', 'Head', I['yanak'], I['yanak'] + kis * o_, z)]
    arm = iskelet(ad, K); yarim_kemik(arm, ['Jaw', 'LidUp.L', 'LidUp.R']); vl = bpy.context.view_layer; vl.objects.active = arm; bpy.ops.object.mode_set(mode='EDIT'); e = arm.data.edit_bones
    for y in ('.L', '.R'): e['MouthCorner' + y].parent = e['JawHalf']                          # agiz acilinca kose yarim iner; gulumseme bunun ustune biner
    bpy.ops.object.mode_set(mode='OBJECT'); return arm

def cene_arka(q, I): D, m0 = I['D'], I['cene']['mentese']; return .45 * D * np.clip((m0[2] - .45 * D - q[:, 2]) / (.5 * D), 0, 1)      # cene kosesi mentesenin altinda daha geriye uzanir; kulak hizasinda 0
def yay(P, E, sabit, tur=1500, tol=1e-7):
    """Verilen noktalarda verilen degeri tutar, arayi ag boyunca duzgun doldurur (harmonik). sabit: dizi, NaN = serbest. Dudak yarigi acik oldugu icin alt dudaktan uste atlamaz."""
    a, b = E[:, 0], E[:, 1]; n = len(P); k = 1 / np.linalg.norm(P[a] - P[b], axis=1).clip(1e-9); s = ~np.isnan(sabit); x = np.where(s, sabit, 0.); top = np.bincount(a, k, n) + np.bincount(b, k, n)
    L = lambda v: top * v - np.bincount(a, k * v[b], n) - np.bincount(b, k * v[a], n); r = np.where(s, 0, -L(x)); M = 1 / top.clip(1e-12); y = M * r; p = y.copy(); ry = r @ y; r0 = math.sqrt(r @ r) + 1e-30
    for _ in range(tur):
        q = np.where(s, 0, L(p)); al_ = ry / max(p @ q, 1e-30); x += al_ * p; r -= al_ * q
        if math.sqrt(r @ r) < tol * r0: break
        y = M * r; r2 = r @ y; p = y + r2 / ry * p; ry = r2
    return x
def kapak_acilari(g, alt_pay=.25, bin_=.07):
    """Kapanma cizgisi: ust kapak acikligin buyuk kismini iner, alt kapak alt_pay kadar cikar. Her x icin gereken aci; en buyugu kemigin acisi, orani agirlik olur."""
    x, yu, yl = g['xs'], g['yu'], g['yl']; yc = yl + alt_pay * (yu - yl); h = np.sqrt(np.maximum(1.08 ** 2 - x * x, .12)); T = lambda y: np.arctan2(y, np.sqrt(np.maximum(h * h - y * y, .05))); ac = np.clip((yu - yl) / .18, 0, 1); a, b = (T(yu) - T(yc - bin_ * ac)), (T(yc) - T(yl)); a[[0, -1]] = b[[0, -1]] = 0; return a, b
def yuz_agirla(o, arm, I):
    """Katman katman: Neck/Head -> cene -> dudak -> agiz kosesi -> yanak -> kas -> kapaklar. Her katman altindakinden pay alir. (ad, W) doner."""
    P, E = nokta(o), komsu(o); D, g, B = I['D'], I['goz'], I['bolge']; ad = [b.name for b in arm.data.bones if b.use_deform]; W = np.zeros((len(P), len(ad))); j = ad.index; q = P.copy(); q[:, 0] = abs(q[:, 0]); n = len(P)
    maske = lambda *a: np.isin(np.arange(n), np.concatenate([B[k] for k in a if k in B])); parca = maske('goz_kure', 'goz_ak', 'ust_dis', 'alt_dis', 'dil'); ic = maske('agiz_ic')
    def kat(kemik, w, yan=False, yarim=False, gen=.12):
        """yan: .L ve .R ayri; w sol icin simetrik hesaplanmistir"""
        for y in (('.L', 1), ('.R', -1)) if yan else (('', 0),):
            t = np.where(parca, 0, np.clip(w, 0, 1)); t = t * np.where(P[:, 0] * y[1] > 1e-7, 1, np.where(abs(P[:, 0]) <= 1e-7, .5, 0)) if yan == 'kes' else t * (1 if not yan else (sm(.5 + P[:, 0] * y[1] / (gen * D))))
            if yarim: W[:] *= np.maximum(1 - 2 * t, 0)[:, None]; W[:, j(kemik + 'Half' + y[0])] += 1 - abs(2 * t - 1); W[:, j(kemik + y[0])] += np.maximum(2 * t - 1, 0)
            else: W[:] *= (1 - t)[:, None]; W[:, j(kemik + y[0])] += t
    # ---- boyun / kafa: bogazdan enseye egik duzlem
    a, b = I['bogaz'], I['ense']; d = b - a; nr = bir(V3(0, -d[2], d[1])); h = sm(((q - a) @ nr) / (.65 * D) + .5); W[:, j('Head')] = h; W[:, j('Neck')] = 1 - h
    # ---- cene: dudaklarda verilen deger, cenede 1, ustte ve arkada 0; arasi ag boyunca
    ko, m0, uc = I['agiz']['kose'], I['cene']['mentese'], I['cene']['uc']; s = np.full(n, np.nan); s[(q[:, 2] > I['burun_alti']) & ~ic] = 0; s[(q[:, 1] > m0[1] - .10 * D + cene_arka(q, I)) & ~ic] = 0; s[(q[:, 2] < uc[2] - .65 * D) & (q[:, 1] > uc[1] + .55 * D)] = 0
    s[(np.linalg.norm((q - uc) / (.40, .27, .32), axis=1) < D) & (q[:, 2] < ko[2] - .16 * D) & ~ic] = 1; k = .5 * (1 - np.maximum(1 - np.clip(q[:, 0] / ko[0], 0, 1) ** 2, 0) ** .85)      # acilinca oval; dogrusal gecis agzi baklavaya cevirir
    U = np.flatnonzero(maske('ust_dudak', 'agiz_ic_ust')); A_ = np.flatnonzero(maske('alt_dudak', 'agiz_ic_alt')); hal = np.zeros(n, int); [hal.__setitem__(B['agiz_halka%d' % r], r) for r in range(20) if 'agiz_halka%d' % r in B]; U, A_ = U[hal[U] <= I['dudak_halka']], A_[hal[A_] <= I['dudak_halka']]
    s[U] = k[U]; s[A_] = 1 - k[A_]; s[np.flatnonzero(maske('dudak_kose', 'agiz_ic_kose') & (hal <= 2))] = .5; s[maske('agiz_ic_ust')] = k[maske('agiz_ic_ust')]; s[maske('agiz_ic_alt')] = 1 - k[maske('agiz_ic_alt')]; s[parca] = 0; c = yay(P, E, s); c = yumusat(c[:, None], E, 25, maske=~((s == 0) | maske('ust_dudak', 'alt_dudak', 'dudak_kose', 'agiz_ic') & (hal <= I['dudak_halka'])))[:, 0]; I['cene_payi'] = c
    # agiz kosesi JawHalf'a bagli, .5 cene getirir: altindaki katmandan o kadar dusulur, agiz acilisi kosenin genisliginden etkilenmez
    kn = np.flatnonzero(maske('dudak_kose') & (hal == 0)); u = yuzeyden(P, E, kn, D) * (1 + 1.2 * sm((ko[0] - q[:, 0]) / (.18 * D))); tk = .96 * (1 - sm((u - .03 * D) / (.56 * D))); la = maske('agiz') * (1 - sm((hal - 4) / 4)); tk = la * np.minimum(tk, 1 - abs(2 * c - 1)) + (1 - la) * tk; kat('Jaw', (c - .5 * tk) / (1 - tk), yarim=True)
    # ---- dudak ortasi: ustu ust dudaga, alti alt dudaga
    ust = 1 - sm(np.clip(c / .5, 0, 1)); alt = sm(np.clip((c - .5) / .5, 0, 1)); yk = lambda m_, en, boy: (1 - sm(abs(q[:, 0]) / en)) * (1 - sm(np.linalg.norm((q - m_)[:, 1:], axis=1) / boy)); kat('LipUp', .9 * ust * yk(I['dudak_ust'], .40 * D, .26 * D)); kat('LipLow', .9 * alt * yk(I['dudak_alt'], .40 * D, .26 * D))
    # ---- agiz kosesi ve yanak: yuzeyden uzaklik
    kat('MouthCorner', tk, yan=True)
    x, y = (q - g['c']) @ g['u'] / g['R'], (q - g['c']) @ g['w'] / g['R']; xk = np.clip(x, g['xs'][0], g['xs'][-1]); yu, yl = np.interp(xk, g['xs'], g['yu']), np.interp(xk, g['xs'], g['yl'])
    yn = np.linalg.norm((q - I['yanak']) / (1.15, 1.4, .95), axis=1); kat('Cheek', .85 * (1 - sm((yn - .06 * D) / (.50 * D))) * (~ic) * (1 - sm((y + .95) / .45)), yan=True)
    # ---- kas: cizgi boyunca ic/dis, yukari alna uzun, asagi kapaga kisa soner
    kz = np.interp(q[:, 0], *np.array(I['kas']).T); dz = (q[:, 2] - kz) / D; dik = np.where(dz > 0, 1 - sm((dz - .08) / .75), 1 - sm((-dz - .06) / .24)) * (q[:, 1] < I['goz']['c'][1] + .55 * D); xi, xo = I['kas_ic'][0], I['kas_dis'][0]; t = sm((q[:, 0] - xi) / (xo - xi)); son = 1 - sm((q[:, 0] - xo) / (.42 * D)); kat('BrowIn', .95 * dik * (1 - t), yan=True, gen=.40); kat('BrowOut', .95 * dik * t * son / (1 - .95 * dik * (1 - t)).clip(.05), yan=True)
    # ---- kapaklar: cizgideki pay kapanma acisindan; ustte katlantiya kadar tam, kas altinda biter
    au, al_ = kapak_acilari(g); I['kapat'] = math.degrees(au.max()), math.degrees(al_.max()); icte = (x > g['xs'][0] - .35) & (x < g['xs'][-1] + .35) & (np.linalg.norm(q - g['c'], axis=1) < 3 * g['R']) & ((q - g['c']) @ g['f'] > -.5 * g['R'])
    eu, el = np.interp(x, g['xs'], au / au.max(), left=0, right=0), np.interp(x, g['xs'], al_ / al_.max(), left=0, right=0); du, dl = y - yu, yl - y; iu, il = maske('ust_kapak_ic'), maske('alt_kapak_ic')
    kat('LidLow', np.where(il, el, np.where(maske('alt_kapak') | ((dl > .2) & ~maske('ust_kapak', 'ust_kapak_ic')), el * (1 - sm((dl - .15) / .75)), 0)) * icte, yan='kes')
    kat('LidUp', np.where(iu, eu, np.where(maske('ust_kapak') | ((du > .2) & ~maske('alt_kapak', 'alt_kapak_ic')), eu * (1 - sm((du - .20) / .95)), 0)) * icte, yan='kes', yarim=True)
    # ---- tek kemige bagli parcalar
    for k_, b_ in (('ust_dis', 'Head'), ('goz_ak', 'Head'), ('alt_dis', 'Jaw'), ('dil', 'Jaw')): W[B[k_]] = 0; W[B[k_], j(b_)] = 1
    for i in B['goz_kure']: W[i] = 0; W[i, j('Eye.L' if P[i, 0] > 0 else 'Eye.R')] = 1
    W = sinirla(W, esik=.004); yaz(o, arm, ad, W); denetle(P, W, ad, arm); return ad, W

def yuz_pozlari(arm, I):
    """Buyuklukler D'ye oran (K kursu mimik notlari); aci derece. kaydir: kemigi armature uzayinda tasir, .R aynasi kendiliginden."""
    D = I['D']; ku, ka = I['kapat']
    def kaydir(a, x=0, y=0, z=0):
        if a in arm.pose.bones: it(arm, a, (x * D, y * D, z * D))
        else: it(arm, a + '.L', (x * D, y * D, z * D)); it(arm, a + '.R', (-x * D, y * D, z * D))
    def dn(a, der): [don(arm, b, der) for b in ([a] if a in arm.pose.bones else [a + '.L', a + '.R'])]
    ac = I['goz']['R'] / D; on = I['goz']['f'] * .035 * ac
    def kirp(t=1.): dn('LidUp', ku * t); dn('LidLow', ka * t); kaydir('LidUp', *(on * t))         # kapak kornea ustunden gecerken cok az one
    def bak(yan=0, asagi=0):                                                                 # yan +: karakterin soluna; kapak bakisi izler
        [don(arm, 'Eye' + y, a, e) for y in ('.L', '.R') for a, e in ((asagi, (1, 0, 0)), (yan, (0, 0, 1)))]; dn('LidUp', asagi * (.60 if asagi > 0 else .30)); dn('LidLow', -asagi * .30 if asagi > 0 else -asagi * .15)
    def agiz(): dn('Jaw', 20); kaydir('LipUp', z=.015); kaydir('MouthCorner', x=-.03)
    def gul(): dn('Jaw', 3); kaydir('MouthCorner', .085, .05, .11); kaydir('Cheek', .03, -.01, .07); kaydir('LipUp', y=.02, z=.035); kaydir('LipLow', y=.02, z=.0); dn('LidLow', ka * .6); dn('LidUp', ku * .10); kaydir('BrowOut', z=.01)
    def kiz(): kaydir('BrowIn', -.035, -.01, -.10); kaydir('BrowOut', -.01, 0, .01); dn('LidUp', ku * .16); dn('LidLow', ka * .7); kaydir('MouthCorner', -.01, 0, -.045); kaydir('LipUp', z=-.012); kaydir('LipLow', z=.02); kaydir('Cheek', 0, 0, .025); dn('Jaw', -.5)
    def sas(): kaydir('BrowIn', z=.17); kaydir('BrowOut', z=.15); dn('LidUp', -ku * .20); dn('LidLow', -ka * .3); dn('Jaw', 17); kaydir('MouthCorner', -.05, -.02, .0); kaydir('LipLow', y=-.01)
    return {'durus': lambda: 0, 'agiz_acik': agiz, 'gulumseme': gul, 'goz_kirpma': kirp, 'kizgin': kiz, 'saskin': sas, 'bakis_yan': lambda: bak(30, 0), 'bakis_asagi': lambda: bak(0, 25), 'bakis_yukari': lambda: bak(0, -20), 'kirp_25': lambda: kirp(.25), 'kirp_50': lambda: kirp(.5), 'kirp_75': lambda: kirp(.75)}

def yuz_sina(o, arm, POZ, I, sessiz=False):
    """Her poz: kapak-goz mesafesi (- batma), kapali gozde gorunen goz, kenar uzamasi, ters donen ucgen, kafatasi/kulak/ense kaymasi, dudaktan cikan dis."""
    sifirla(arm); P0, T, E = al(o), ucgen(o), komsu(o); B, g, D = I['bolge'], I['goz'], I['D']; n = len(P0); R = g['R']; S = []; SON = {}; kure = np.isin(np.arange(n), B['goz_kure']); dis = np.isin(np.arange(n), np.r_[B['ust_dis'], B['alt_dis']]); ten = ~(np.isin(np.arange(n), np.r_[B['goz_kure'], B['goz_ak'], B['ust_dis'], B['alt_dis'], B['dil']]))
    q = P0.copy(); q[:, 0] = abs(q[:, 0]); m0 = I['cene']['mentese']; uz = ten & ((q[:, 2] > I['kas_dis'][2] + .95 * D) | (q[:, 1] > m0[1] + .06 * D + cene_arka(q, I))); ice = np.isin(np.arange(n), B['agiz_ic']); yn = ten & ~ice & (np.linalg.norm(q - g['c'], axis=1) > 1.9 * R) & (q[:, 1] < m0[1]); kp = np.unique(np.concatenate([B[k] for k in ('ust_kapak', 'alt_kapak', 'ust_kapak_ic', 'alt_kapak_ic')])); kp = kp[(P0[kp, 0] > 0) & (((P0[kp] - g['c']) @ g['f']) > .2 * R)]; ks = set(kp.tolist()); kt = np.array([t for t in T if all(int(i) in ks for i in t)])
    gk = B['goz_kure'][P0[B['goz_kure'], 0] > 0]; GT = T[np.isin(T, gk).all(1)]; kenar = np.array([i for i in B['goz_halka2'] if P0[i, 0] > 0 and i in ks and abs((P0[i] - g['c']) @ g['u']) < .75 * R]); dol = lambda P, t: np.cross(P[t[:, 1]] - P[t[:, 0]], P[t[:, 2]] - P[t[:, 0]]); kic = np.isin(np.arange(n), np.concatenate([B[k] for k in B if k.startswith('kapak_kose_ic') or k.endswith('kapak_ic')])); TT = T[ten[T].all(1) & ~ice[T].any(1) & ~kic[T].any(1)]; N0 = dol(P0, TT); al0 = np.linalg.norm(N0, axis=1); TT, N0 = TT[al0 > 1e-10], N0[al0 > 1e-10]
    ed = E[yn[E].all(1)]; du = E[np.isin(E, np.unique(np.concatenate([B[k] for k in ('ust_dudak', 'alt_dudak', 'dudak_kose')]))).all(1)]; L0 = lambda e, P: np.linalg.norm(P[e[:, 0]] - P[e[:, 1]], axis=1)
    for ad, f in POZ.items():
        sifirla(arm); f(); P = al(o); mer = V3(arm.pose.bones['Eye.L'].head); BT = BVHTree.FromPolygons(P.tolist(), GT.tolist()); isr = lambda X: np.array([(lambda h: (1 if (Vector(x) - h[0]).dot(h[1]) > 0 else -1) * h[3])(BT.find_nearest(Vector(x))) for x in X]); X = np.r_[P[kp], P[kt].mean(1), (P[kt[:, 0]] + P[kt[:, 1]]) / 2]; bat = 1000 * isr(X); ara = 1000 * isr(P[kenar])
        BH = BVHTree.FromPolygons(P.tolist(), T.tolist()); gor = top = 0
        for a in np.linspace(g['xs'][0] - .1, g['xs'][-1] + .1, 61):
            for b in np.linspace(-1.1, .8, 51):
                h = BH.ray_cast(Vector(g['c'] + R * (a * g['u'] + b * g['w'] + 4 * g['f'])), Vector(-g['f'])); top += 1; gor += h[0] is not None and (int(T[h[2]][0]) in I['_goz_kume'])
        u1, u2 = L0(ed, P) / L0(ed, P0).clip(1e-9), L0(du, P) / L0(du, P0).clip(1e-9); tm = (dol(P, TT) * N0).sum(1) < 0; ters = int(tm.sum()); I.setdefault('ters_yer', {})[ad] = P0[TT[tm]].mean(1); I.setdefault('batma_yer', {})[ad] = [(round(float((X0[i] - g['c']) @ g['u'] / R), 2), round(float((X0[i] - g['c']) @ g['w'] / R), 2), round(float(bat[i]), 2)) for i in bat.argsort()[:6]] if (X0 := np.r_[P0[kp], P0[kt].mean(1), (P0[kt[:, 0]] + P0[kt[:, 1]]) / 2]) is not None else 0; kay = 1000 * np.linalg.norm(P - P0, axis=1);
        dc = 0
        for i in np.flatnonzero(dis)[::3]:                                                  # disin onunde hep et ya da acik agiz olmali; dis tene dogru cikmissa arkadan carpar
            h = BH.ray_cast(Vector(P[i]) + Vector((0, 4e-4, 0)), Vector((0, 1, 0)), .02); 
            if h[0] is not None and ten[T[h[2]]].all() and not ice[T[h[2]]].any() and h[1].y < 0: dc += 1
        r = dict(batma=float(min(bat.min(), 0)), bosluk=float(ara.max()), gorunen=100 * gor / top, yanak99=float(np.percentile(u1, 99)), yanak_max=float(u1.max()), yanak_min=float(np.percentile(u1, 1)), dudak99=float(np.percentile(u2, 99)), dudak_max=float(u2.max()), ters=ters, kafatasi=float(kay[uz].max()), dis_cikan=dc); SON[ad] = r; s = []
        if r['batma'] < -.05: s.append('kapak goze %.2f mm batiyor' % -r['batma'])
        if ad == 'goz_kirpma' and gor: s.append('goz tam kapanmadi')
        if r['kafatasi'] > .05: s.append('kafatasi/kulak/ense oynuyor')
        if ters: s.append('%d ters ucgen' % ters)
        if dc: s.append('%d dis noktasi tenden cikti' % dc)
        S += ['%s: %s' % (ad, x) for x in s]
        if not sessiz: print('YUZ %-13s batma %.2f mm | kapak-goz en cok %.2f mm | gorunen goz %%%.1f | yanak uzama %%99 %.2f en cok %.2f, kisalma %.2f | dudak %%99 %.2f en cok %.2f | ters %d | kafatasi+kulak+ense %.3f mm%s' % (ad, r['batma'], r['bosluk'], r['gorunen'], r['yanak99'], r['yanak_max'], r['yanak_min'], r['dudak99'], r['dudak_max'], ters, r['kafatasi'], '' if not s else '   <-- ' + ', '.join(s)), flush=True)
    sifirla(arm); return S, SON

# ---- kapali kapakta isik: konumu degismeyen, yalniz normal tasiyan sekil
def _kemik_D(arm): return {p.name: np.array((p.matrix @ p.bone.matrix_local.inverted()).to_3x3()) for p in arm.pose.bones}
def normaller(o):
    m = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data; N = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('normal', N); return N.reshape(-1, 3)
def kapak_noktalari(o, pay=.3):
    G = {g.index: g.name for g in o.vertex_groups}; return np.array([v.index for v in o.data.vertices if sum(g.weight for g in v.groups if G[g.group].startswith('Lid')) > pay])
def kapak_normali(o, arm, POZ, I, ad='KapakNormal'):
    """Motor normali kemikle dondurur; kapak goz ustunde kayarken bu yanlis olur (kapali goz koyu gorunur). Kapali pozun gercek normali kemik donusunun tersiyle durusa cekilir, fark sekle yazilir.
    Konum farki 0. Deger: LidUp'in kapanma acisi / kapali aci. Unity'ye sekil_json + KapakNormal.cs tasir. Pozlar bitince, animasyondan once cagir."""
    me = o.data; sifirla(arm); n0 = normaller(o); POZ['goz_kirpma'](); n1 = normaller(o); D = _kemik_D(arm); G = {g.index: g.name for g in o.vertex_groups}; F = np.zeros_like(n0); x = np.array([v.co.x for v in me.vertices])
    for i in np.flatnonzero(np.linalg.norm(n1 - n0, axis=1) > 1e-3):
        M = sum(g.weight * D[G[g.group]] for g in me.vertices[i].groups); F[i] = bir(np.linalg.solve(M, n1[i])) - n0[i]
    sifirla(arm)
    if not me.shape_keys: o.shape_key_add(name='Basis', from_mix=False)
    for y, m in (('.L', x > 0), ('.R', x < 0)):
        k = o.shape_key_add(name=ad + y, from_mix=False); a = me.attributes.new(ad + y, 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', (F * m[:, None]).astype(np.float32).ravel())
        d = k.driver_add('value').driver; d.type = 'SCRIPTED'; v = d.variables.new(); v.name = 'a'; v.type = 'TRANSFORMS'; t = v.targets[0]; t.id = arm; t.bone_target = 'LidUp' + y; t.transform_type = 'ROT_X'; t.rotation_mode = 'SWING_TWIST_X'; t.transform_space = 'LOCAL_SPACE'
        d.expression = 'min(max(a / %.6f, 0), 1)' % math.radians(I['kapat'][0])
    print('kapak normali: %d nokta, en buyuk fark %.0f derece' % ((np.linalg.norm(F, axis=1) > 1e-3).sum(), 2 * math.degrees(math.asin(np.linalg.norm(F, axis=1).max() / 2))))
def sekil_json(yol, o, ad='KapakNormal'):
    """Normal farkini <fbx adi>.json'a ekler (fbx() yazdiktan sonra cagir). Unity FBX'teki sekil normalini almiyor (6000.6'da olculdu); KapakNormal.cs iceri alirken buradan okur."""
    J = json.load(open(yol)) if os.path.exists(yol) else {}; me = o.data; J['sekiller'] = []
    for k in me.shape_keys.key_blocks[1:]:
        if k.name.startswith(ad):
            F = np.empty(len(me.vertices) * 3, np.float32); me.attributes[k.name].data.foreach_get('vector', F); F = F.reshape(-1, 3); i = np.flatnonzero(np.linalg.norm(F, axis=1) > 1e-3)
            J['sekiller'].append(dict(ad=k.name, ag=o.name, P=[round(float(x), 6) for q in i for x in me.vertices[int(q)].co], N=[round(float(x), 5) for x in F[i].ravel()]))
    json.dump(J, open(yol, 'w'), indent=None)
