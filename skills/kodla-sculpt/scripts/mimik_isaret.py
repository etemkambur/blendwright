# -*- coding: utf-8 -*-
"""mimik_isaret.py: isaret noktalarini yuzden olcer (elle vermek yerine baslangic). bul(v, renk, goz) -> sozluk; hepsi [x,y,z], kafa birimi.
Goz: goz nesnelerinin onden gorundugu aciklik. Kas ve dudak: boya. Digerleri: orta kesit ve kulak. Tutmayan nokta JSON dosyasinda elle duzeltilir."""
import numpy as np
def onden(v, e, x0=-.75, z0=-1.1, nx=None, nz=None):
    i, j = np.rint((v[:, 0] - x0) / e).astype(int), np.rint((v[:, 2] - z0) / e).astype(int); m = (i >= 0) & (i < nx) & (j >= 0) & (j < nz) & (v[:, 1] < .1); Y = np.full((nx, nz), np.inf); np.minimum.at(Y, (i[m], j[m]), v[m, 1]); return Y
def bul(v, renk, goz, l=None):
    """l: yuzlerin nokta listesi; verilirse ayri halka olarak kurulmus kapagin kenari dogrudan agdan okunur"""
    from mimik_kapak import halka_bul, NK
    HB = {} if l is None else halka_bul(v, l)
    I = {}; q = v[(np.abs(v[:, 0]) < .008) & (v[:, 1] < .1)]; zz = np.arange(q[:, 2].min(), q[:, 2].max(), .005); j = np.clip(((q[:, 2] - zz[0]) / .005).astype(int), 0, len(zz) - 1); yy = np.full(len(zz), np.inf); np.minimum.at(yy, j, q[:, 1]); m = np.isfinite(yy); yy = np.interp(zz, zz[m], yy[m])
    def uc(a, b, f): k = np.nonzero((zz > a) & (zz < b))[0]; k = k[f(yy[k])]; return [0., float(yy[k]), float(zz[k])]
    I['burun_ucu'] = b = uc(-.55, -.05, np.argmin); GP = np.vstack(goz); e = .005; nx, nz = 301, 361; S, E = (onden(p, e, nx=nx, nz=nz) for p in (v, GP)); ac = E < S; Xg, Zg = -.75 + np.arange(nx) * e, -1.1 + np.arange(nz) * e
    yuzey = lambda x, z: float(v[(np.abs(v[:, 0] - x) < .008) & (np.abs(v[:, 2] - z) < .008), 1].min(initial=-.7)); nokta = lambda x, z: [round(float(x), 4), round(yuzey(x, z), 4), round(float(z), 4)]
    for t, sg in (('L', 1), ('R', -1)):
        a = ac & ((sg * Xg > .05) & (sg * Xg < .60))[:, None] & (Zg > b[2])[None]; ix = np.nonzero(a.sum(1) >= 2)[0]; ix = ix if sg > 0 else ix[::-1]; u = [Zg[a[i]].max() for i in ix]; al = [Zg[a[i]].min() for i in ix]; xx = Xg[ix]
        xi, xd = xx[0] - sg * .012, xx[-1] + sg * .010; I['goz_' + t] = [nokta(xi, (u[0] + al[0]) / 2), nokta(xd, (u[-1] + al[-1]) / 2)]; k = np.linspace(1, len(ix) - 2, 9).round().astype(int); I['kapak_ust_' + t] = [nokta(xx[i], u[i] + .003) for i in k]; I['kapak_alt_' + t] = [nokta(xx[i], al[i] - .003) for i in k]
        zt = max(u)
        if t in HB:
            b0, N, nt = HB[t]; K = v[b0 + np.arange(N) * nt + NK]; m = N // 2 + 1; k = np.linspace(0, 1, 11)[1:-1]; al_ = np.r_[np.arange(N - 1, m - 1, -1)]; y3 = lambda p: [round(float(q), 4) for q in p]; I['goz_' + t] = [y3(K[0]), y3(K[m - 1])]; I['kapak_ust_' + t] = [y3(K[int(q * (m - 1))]) for q in k]; I['kapak_alt_' + t] = [y3(K[al_[int(q * (len(al_) - 1))]]) for q in k]; zt = float(K[:, 2].max())
        # kas: goz ustunde koyu boya
        c = renk.sum(1); m = (sg * v[:, 0] > .02) & (sg * v[:, 0] < .60) & (v[:, 2] > zt + .012) & (v[:, 2] < zt + .22) & (v[:, 1] < -.4); ten = np.median(c[m]); m0 = m; m = m0 & (c < .55 * ten); m = m if m.sum() > 50 else m0 & (c < .91 * ten) & (v[:, 2] > zt + .045); p = v[m]          # ikinci arama: acik renkli (kir) kas; kapak kivriminin ustunden
        if len(p) > 50:
            X = sg * p[:, 0]; x0, x1 = np.percentile(X, [.5, 99.5]); orta = lambda x: nokta(sg * x, np.median(p[np.abs(X - x) < .012, 2])); I['kas_ic_' + t] = orta(x0 + .008); I['kas_orta_' + t] = orta((x0 + x1) / 2 + .02); I['kas_dis_' + t] = orta(x1 - .008)
        else: I['kas_ic_' + t] = nokta(sg * .10, zt + .06); I['kas_orta_' + t] = nokta(sg * .30, zt + .10); I['kas_dis_' + t] = nokta(sg * .47, zt + .05); print('ISARET: kas boyasi yok, kas yeri tahmini', t)
        W = []                                                                             # kanat: burnun en genis yerinde, yanaga inen dik duvarin disi
        for z in np.arange(b[2] - .06, b[2] + .03, .01):
            r = np.arange(.09, .22, .004); y = np.array([yuzey(sg * x, z) for x in r]); W.append((r[np.gradient(y).argmax()], z))
        k = np.median([w[0] for w in W]); I['burun_kanat_' + t] = nokta(sg * k, b[2] - .04)
    # agiz: burun altinda, orta kesitte dudaklar arasindaki en geri yer
    du = uc(b[2] - .36, b[2] - .17, np.argmin); k = np.nonzero((zz < du[2]) & (zz > du[2] - .10))[0]; I['dudak_ust_orta'] = du; o = float(renk[(np.abs(v[:, 0]) < .3) & (np.abs(v[:, 2] - du[2]) < .1) & (v[:, 1] < -.6)].sum(1).max()); 
    m = (np.abs(v[:, 0]) < .30) & (v[:, 2] < du[2] + .01) & (v[:, 2] > du[2] - .09) & (v[:, 1] < -.6); p = v[m]
    def dip(x):
        r = p[np.abs(p[:, 0] - x) < .003]; h = np.arange(du[2] - .085, du[2] + .005, .002); k = np.clip(np.rint((r[:, 2] - h[0]) / .002).astype(int), 0, len(h) - 1); y = np.full(len(h), np.nan)
        for a in np.unique(k): y[a] = r[k == a, 1].max()
        ok = np.isfinite(y); h, y = h[ok], y[ok]; d = y - np.interp(h, [h[0], h[-1]], [y[0], y[-1]]); return h[d.argmax()], float(y[d.argmax()])
    # oluk derinligi: dibin, iki yanindaki en on noktalara gore geriligi
    def oluk(x):
        z, y = dip(x); r = p[np.abs(p[:, 0] - x) < .003]; f = lambda a: r[a, 1].min(initial=y); return z, y, y - max(f((r[:, 2] > z) & (r[:, 2] < z + .02)), f((r[:, 2] < z) & (r[:, 2] > z - .02)))
    I['agiz_orta'] = [0., oluk(0.)[1], float(oluk(0.)[0])]
    for t, sg in (('L', 1), ('R', -1)):
        x = .10; zo = None; D = []                                                        # dik yanakta oluk derinligi esigin altina hic inmez: azalma bitince ya da cizgi ziplayinca da dur
        while x < .29:
            o = oluk(sg * x)
            if o[2] <= .0045 or (x > .16 and zo is not None and abs(o[0] - zo[0]) > .012): break
            if x > .16 and o[2] < .010 and len(D) > 3 and D[-3][2] - o[2] < .0006: x -= .006; zo = D[-3]; break
            D.append(o); zo = o; x += .003
        I['agiz_kose_' + t] = [round(sg * (x - .003), 4), round(zo[1], 4), round(float(zo[0]), 4)]
    I['dudak_alt_orta'] = uc(I['agiz_orta'][2] - .07, I['agiz_orta'][2] - .01, np.argmin); I['burun_kok'] = uc(b[2] + .12, b[2] + .42, np.argmax); I['cene_ucu'] = uc(-1.0, I['dudak_alt_orta'][2] - .20, np.argmin)
    k = q[(q[:, 1] > I['cene_ucu'][1] + .15) & (q[:, 1] < I['cene_ucu'][1] + .35)]; I['cene_alti'] = [0., float(k[:, 1].mean()), float(k[k[:, 2] < I['cene_ucu'][2]][:, 2].max())]; I['boyun_on'] = uc(I['cene_alti'][2] - .30, I['cene_alti'][2] - .15, np.argmin)
    # cene eklemi: kulagin on kenarinin onunde, kulak ortasi yuksekliginde
    k = v[(v[:, 2] > -.6) & (v[:, 2] < .3) & (v[:, 1] > -.15) & (v[:, 1] < .5)]; g = np.abs(k[:, 0]); h = k[g > np.percentile(g, 98)]; I['cene_eklemi'] = [0., round(float(np.percentile(h[:, 1], 5)) - .30, 4), round(float((h[:, 2].min() + h[:, 2].max()) / 2) - .07, 4)]
    return {k: [[round(float(a), 4) for a in p] for p in x] if isinstance(x[0], list) else [round(float(a), 4) for a in x] for k, x in I.items()}
