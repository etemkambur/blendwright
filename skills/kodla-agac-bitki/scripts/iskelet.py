# -*- coding: utf-8 -*-
"""Agac iskeleti: govde, dal, kok yollari ve yaricaplari. Saf numpy, agac boyu H = 1. Oranlar references/govde.md.

    T, kok, p = agac('kahraman', tohum=2)      # T: [(K noktalar, r yaricaplar, kademe)], ilk eleman govde
Ayar degistirmek: agac('kahraman', 2, dal=6, egim=8)"""
import numpy as np
TUR = {  # b: ilk catal, d: bel capi, egim: derece, s: S kivrim (x cap), burul: derece, lob: oluk derinligi, taban/cat: dip ve catal acilmasi, y: dal cikis araligi, aci: alt/ust dal (dikeyden), boy: alt/ust dal boyu, oran: dal/govde capi, kad: kademe, kokR: kok/bel yaricapi, lider: tepe dali, kirik: dalin yon degistirmesi
 'kahraman': dict(b=.42, d=.080, egim=14, s=.35, burul=220, lob=.12, taban=.85, cat=.35, dal=5, y=(.33, .52), aci=(72, 38), boy=(.40, .46), oran=.56, kad=2, kirik=.15, kok=6, kokR=4.0, lider=.45),
 'narin': dict(b=.44, d=.055, egim=4, s=.30, burul=30, lob=.05, taban=.6, cat=.45, dal=5, y=(.42, .47), aci=(66, 30), boy=(.48, .56), oran=.55, kad=3, kok=6, kokR=4.1, lider=.0),
 'bogumlu': dict(b=.51, d=.165, egim=6, s=.35, burul=60, lob=.12, taban=.45, cat=.40, dal=2, y=(.45, .52), aci=(24, 16), boy=(.28, .46), oran=.75, kad=1, kok=12, kokR=2.0, lider=.0),
 'tombul': dict(b=.40, d=.115, egim=6, s=.30, burul=110, lob=.09, taban=.9, cat=.35, dal=4, y=(.33, .46), aci=(62, 34), boy=(.32, .36), oran=.50, kad=2, kok=5, kokR=2.3, lider=.5),
 'cam': dict(b=.95, d=.060, egim=2, s=.20, burul=40, lob=.07, taban=.8, cat=0, dal=0, y=(.18, .93), aci=(100, 55), boy=(.27, .05), oran=.30, kad=1, kok=5, kokR=2.4, lider=0, duz=.18),
 'kuru': dict(b=.46, d=.095, egim=13, s=.60, burul=260, lob=.15, taban=1.2, cat=.30, dal=5, y=(.30, .54), aci=(80, 30), boy=(.42, .50), oran=.50, kad=3, kok=6, kokR=3.2, lider=.5, kirik=.38, kalk=.35)}
AL = np.radians(137.5); nr = lambda v: v / np.linalg.norm(v)
def yon(aci, az): a = np.radians(aci); return np.array([np.sin(a) * np.cos(az), np.sin(a) * np.sin(az), np.cos(a)])
def govde_r(t, p):
    r = 1 + p['taban'] * np.exp(-t / .13) + p['cat'] * np.exp(-(1 - t) / .07)
    if 'duz' in p: r = r * (1 - (1 - p['duz']) * t)
    return p['d'] / 2 * r
def dal(P, d, L, r0, uc, kalk, rng, n=7, kirik=.10):
    K = [P]; d = nr(d)
    for i in range(n - 1): d = nr(d + kalk * np.array([0, 0, 1]) / (n - 1) + rng.normal(0, kirik, 3)); K.append(K[-1] + d * L / (n - 1))
    t = np.linspace(0, 1, n); return np.array(K), r0 * (1 - (1 - uc) * t ** .8)
def agac(tur='kahraman', tohum=0, **ayar):
    p = dict(TUR[tur]); p.update(ayar); rng = np.random.default_rng(tohum); az0 = p.get('az', rng.uniform(0, 6.28)); T = []; kr = p.get('kirik', .10); kalk = p.get('kalk', .45)
    t = np.linspace(0, 1, 12); D = p['d']; e = np.array([np.cos(az0), np.sin(az0)]); q = np.array([-e[1], e[0]]); lean = np.tan(np.radians(p['egim'])) * p['b'] * t ** 1.3; s = p['s'] * D * np.sin(2 * np.pi * t) * np.sin(np.pi * t) * 1.3
    G = np.c_[lean[:, None] * e + s[:, None] * q, t * p['b']]; T.append((G, govde_r(t, p), 0)); at = lambda z: np.array([np.interp(z, G[:, 2], G[:, k]) for k in range(3)]); n = p['dal']
    def cocuk(K, r, kad, L):
        if kad >= p['kad']: return
        m = 2 if kad == 1 else 1; yan = rng.choice([-1, 1])
        for j in range(m):
            u = [.48, .72][j] + rng.uniform(-.06, .06); i = u * (len(K) - 1); a = int(i); P = K[a] + (K[a + 1] - K[a]) * (i - a); d = nr(K[a + 1] - K[a]); k = nr(np.cross(d, [0, 0, 1]) + 1e-6) * yan * (-1) ** j; w = np.radians(rng.uniform(35, 50)); L2 = L * rng.uniform(.42, .58)
            K2, r2 = dal(P, np.cos(w) * d + np.sin(w) * k, L2, np.interp(u, np.linspace(0, 1, len(r)), r) * rng.uniform(.6, .75), .35, .5, rng, 5, kr); T.append((K2, r2, kad + 1)); cocuk(K2, r2, kad + 1, L2)
    for i in range(n):
        f = (i + rng.uniform(.2, .8)) / n; z = p['y'][0] + (p['y'][1] - p['y'][0]) * f; P = at(min(z, p['b'] * .98)); ac = np.interp(f, [0, 1], p['aci']) + rng.uniform(-6, 6); az = az0 + np.pi * .6 + i * (np.pi + .5 if n == 2 else AL) + rng.uniform(-.3, .3); L = np.interp(f, [0, 1], p['boy']) * rng.uniform(.88, 1.12)
        r0 = p['oran'] * np.interp(z, G[:, 2], govde_r(t, {**p, 'cat': 0})) * rng.uniform(.85, 1.1); K, r = dal(P, yon(ac, az), L, r0, .3 if tur != 'bogumlu' else .8, kalk, rng, 7, kr); T.append((K, r, 1)); cocuk(K, r, 1, L)
    if p['lider']: K, r = dal(G[-1], nr(G[-1] - G[-3]) * .5 + [0, 0, .5], 1 - p['b'], p['lider'] * D / 2 * 1.25, .3, .3, rng, 7, kr); T.append((K, r, 1)); cocuk(K, r, 1, 1 - p['b'])
    kok = []
    if p['kok']:
        w = np.cumsum(rng.uniform(.7, 1.3, p['kok'])); w = w / w[-1] * 2 * np.pi + az0
        for a in w:
            R = D / 2 * p['kokR'] * rng.uniform(.8, 1.2) * (1 - .18 * np.cos(a - az0)); x = np.array([.18 * D / 2, .85 * D / 2, .55 * (R - D / 2) + D / 2, R]); z = np.array([1.45, .68, .20, -.12]) * min(D, .09); b = a + rng.normal(0, .14, 4) * [0, .3, .7, 1]; kc = D / 2 * (.45 if p['kok'] < 9 else .32)
            kay = np.array([at(max(0, q))[:2] for q in z]); kok.append((np.c_[x * np.cos(b) + kay[:, 0], x * np.sin(b) + kay[:, 1], z], kc * np.array([1.1, 1.15, .84, .36]), 1))
    return T, kok, p
