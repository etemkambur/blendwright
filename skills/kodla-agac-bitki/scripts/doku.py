# -*- coding: utf-8 -*-
"""Bitki atlasi (yaprak kartlari + renk paleti) ve dosenen kabuk dokusu; saf numpy, elle boyanmis gorunum.

    from doku import *; atlas(klasor); kabuk(klasor, 'mese')
Atlas 2048x1024, 8 yuva (512): ust sira yaprak0-3, alt sira cam0, cam1, egrelti, palet. UV icin yuva(ad), palet(ad, v).
Alfa kesmeli; RGB alfanin disina tasirilir (mip'te kara kenar cikmaz)."""
import numpy as np, os
YUVA = {'yaprak0': (0, 1), 'yaprak1': (1, 1), 'yaprak2': (2, 1), 'yaprak3': (3, 1), 'cam0': (0, 0), 'cam1': (1, 0), 'egrelti': (2, 0), 'palet': (3, 0)}
# palet sutunu: (dip rengi, uc rengi) sRGB 0-255. Rengi buradan degistir.
PALET = {'cimen': ((74, 112, 52), (152, 184, 78)), 'cimen_kuru': ((104, 120, 56), (200, 180, 100)), 'sap': ((72, 104, 50), (120, 156, 70)), 'genis': ((52, 104, 66), (128, 178, 96)),
         'pembe': ((196, 84, 130), (246, 168, 190)), 'sari': ((226, 146, 40), (252, 214, 84)), 'beyaz': ((184, 188, 184), (226, 224, 214)), 'mor': ((104, 78, 176), (172, 146, 232)),
         'gobek': ((176, 104, 30), (244, 186, 60)), 'ic_yaprak': ((34, 66, 44), (62, 100, 50)), 'ic_cam': ((24, 52, 48), (44, 82, 62)), 'kirmizi': ((150, 30, 34), (226, 74, 60)),
         'kabuk': ((92, 70, 54), (128, 102, 80)), 'genis2': ((40, 90, 74), (104, 160, 110)), 'yosun': ((70, 98, 44), (140, 164, 70)), 'toprak': ((104, 82, 58), (150, 124, 88))}
def yuva(ad, pay=.012):
    """(u0, v0, u1, v1)"""
    x, y = YUVA[ad]; return (x + pay) / 4, (y + pay) / 2, (x + 1 - pay) / 4, (y + 1 - pay) / 2
def palet(ad, v):
    """Renk sutununun ortasi; v 0 dip, 1 uc (dizi olur)."""
    u0, v0, u1, v1 = yuva('palet', .02); v = np.asarray(v, float); return np.stack([np.full(v.shape, u0 + (list(PALET).index(ad) + .5) / 16 * (u1 - u0)), v0 + np.clip(v, 0, 1) * (v1 - v0) * .22], -1)
def ic_uv(n, tohum=0):
    """Ic hacmin n ucgeni icin sik koyu yaprak seridinden rastgele ucgen UV'si (n*3, 2): duz koyu top yerine yaprak okunur."""
    r = np.random.default_rng(tohum); u0, v0, u1, v1 = yuva('palet', .02); a = r.uniform(0, 6.28, n)[:, None] + np.array([0, 2.094, 4.189]); q = np.stack([r.uniform(.13, .87, n)[:, None] + .115 * np.cos(a), .375 + .108 * np.sin(a)], -1).reshape(-1, 2); return q * [u1 - u0, v1 - v0] + [u0, v0]
def genis_uv(t, e):
    """Palet yuvasinin ust yarisi: opak genis yaprak resmi. t boy 0-1, e en 0-1 (orta damar .5)."""
    u0, v0, u1, v1 = yuva('palet', .02); return np.stack([u0 + np.asarray(t) * (u1 - u0), v0 + (.52 + .48 * np.asarray(e)) * (v1 - v0)], -1)
S = lambda x, a, b: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
def tuval(px=512, kat=2): n = px * kat; return np.zeros((n, n, 4), np.float32)
def yaprak_ciz(T, dip, aci, boy, en, renk, oran=1., egri=0., a=.55, b=.75, damar=5, golge=.45, rng=None, sade=False):
    """dip: (x,y) 0-1 (y yukari), aci derece (0 yukari, + saga), boy/en yuvanin yuksekligine gore. a,b: dip ve uc sivriligi. oran: yuvanin gercek en/boyu."""
    n = T.shape[0]; w = np.radians(aci); t = np.array([np.sin(w), np.cos(w)]); q = np.array([t[1], -t[0]]); R = boy * 1.15
    x0, x1 = [int(np.clip(v * n, 0, n)) for v in (dip[0] - R / oran, dip[0] + R / oran)]; y0, y1 = [int(np.clip(v * n, 0, n)) for v in (dip[1] - R, dip[1] + R)]
    if x1 <= x0 or y1 <= y0: return
    X, Y = np.meshgrid((np.arange(x0, x1) + .5) / n, (np.arange(y0, y1) + .5) / n); X = (X - dip[0]) * oran; Y = Y - dip[1]
    u = (X * t[0] + Y * t[1]) / boy; v = X * q[0] + Y * q[1] - egri * boy * u * u; us = np.clip(u, 1e-4, 1 - 1e-4); m = a / (a + b); g = us ** a * (1 - us) ** b / (m ** a * (1 - m) ** b) * en / 2
    d = np.where((u > 0) & (u < 1), g - np.abs(v), -1.); px = 1. / n; M = np.clip(d / px * .7 + .5, 0, 1)[..., None]; Go = S(d, -.022, .004)[..., None] * golge
    A = T[y0:y1, x0:x1]; A[..., :3] *= 1 - Go * (1 - M)
    r = np.array(renk[0], np.float32) + (np.array(renk[1], np.float32) - renk[0]) * S(us, .0, .95)[..., None]; k = v / np.maximum(g, 1e-5)
    if sade: r = r * (1 + .10 * np.sign(k) * S(np.abs(k), 0, .5))[..., None]
    else:
        r = r * (1 + .09 * np.where(k > 0, 1, -1) * S(np.abs(k), .02, .14))[..., None]                         # iki yari ayri ton: katlanmis yaprak
        dm = np.abs(((us - .30 * np.abs(k) * en / boy * 1.2) * damar) % 1 - .5); r = r * (1 - .07 * S(dm, .16, .0) * S(np.abs(k), 1., .5))[..., None]
        r = r * (1 + .22 * S(np.abs(v), .006 + .006 * (1 - us), .001))[..., None] * (1 + .10 * S(np.abs(k), .72, .95))[..., None]
    A[..., :3] = A[..., :3] * (1 - M) + np.clip(r, 0, 1) * M; A[..., 3:] = A[..., 3:] * (1 - M) + M
def cizgi(T, p, q, kal, renk, oran=1.):
    n = T.shape[0]; X, Y = np.meshgrid((np.arange(n) + .5) / n, (np.arange(n) + .5) / n); p, q = np.array(p, float), np.array(q, float); d = q - p; d[0] *= oran; L = (d ** 2).sum(); X = (X - p[0]) * oran; Y = Y - p[1]
    t = np.clip((X * d[0] + Y * d[1]) / L, 0, 1); u = np.hypot(X - t * d[0], Y - t * d[1]); M = np.clip((kal * (1 - .6 * t) - u) * n * .7 + .5, 0, 1)[..., None]; T[..., :3] = T[..., :3] * (1 - M) + np.array(renk, np.float32) * M; T[..., 3:] = T[..., 3:] * (1 - M) + M
def kucult(T, kat=2):
    n = T.shape[0] // kat; P = T.reshape(n, kat, n, kat, 4).mean((1, 3)); P[..., :3] /= np.maximum(P[..., 3:], 1e-4); return P                       # renk zaten alfayla carpili birikti; bir daha carpmak yaprak kenarina kara cizgi koyar
def tasir(T):
    """Mip flooding: bos alan komsu yaprak rengiyle dolar."""
    P = [np.concatenate([T[..., :3] * T[..., 3:], T[..., 3:]], -1)]
    while P[-1].shape[0] > 1: a = P[-1]; h, w = a.shape[0] // 2, max(1, a.shape[1] // 2); P.append(a.reshape(h, 2, w, a.shape[1] // w, 4).mean((1, 3)))
    r = P[-1][..., :3] / np.maximum(P[-1][..., 3:], 1e-6)
    for a in P[-2::-1]:
        r = np.repeat(np.repeat(r, a.shape[0] // r.shape[0], 0), a.shape[1] // r.shape[1], 1); w = np.clip(a[..., 3:] * 4, 0, 1); r = r * (1 - w) + a[..., :3] / np.maximum(a[..., 3:], 1e-6) * w
    return np.concatenate([np.where(T[..., 3:] > .02, T[..., :3], r), T[..., 3:]], -1)
c = lambda *v: np.array(v, float) / 255
def yaprak_karti(tohum, sayi=18, renk=(c(66, 112, 52), c(150, 186, 78)), boy=(.23, .30), en=.60):
    """Dali kartin alt ortasinda, yapraklari yelpaze gibi acilan demet. Arkadakiler koyu, ondekiler acik."""
    rng = np.random.default_rng(tohum); T = tuval(); K = [((.5, .02), (.5 + rng.uniform(-.05, .05), .64)), ((.5, .12), (.30, .40)), ((.5, .12), (.70, .40))]
    for p, q in K: cizgi(T, p, q, .011, c(96, 80, 50))
    L = []
    for i in range(sayi):
        f = (i + .5) / sayi; s = i % 3; p, q = K[(0, 1, 2)[s]]; t = [.35, .62, .88, 1., .5][(i // 3) % 5] + rng.uniform(-.05, .05); P = np.array(p) + (np.array(q) - p) * min(t, 1); yon = np.degrees(np.arctan2(q[0] - p[0], q[1] - p[1])); a = yon + (0 if t > .96 else (-1) ** (i // 3 + s) * rng.uniform(38, 66)) + rng.uniform(-10, 10)
        L.append((P, a, rng.uniform(*boy), f))
    for P, a, b, f in L: k = .74 + .30 * f + rng.uniform(-.04, .04); yaprak_ciz(T, P, a, b, b * en, (renk[0] * k, renk[1] * k), egri=rng.uniform(-.16, .16), rng=rng)
    T = kucult(T); e = max(T[:3, :, 3].max(), T[-3:, :, 3].max(), T[:, :3, 3].max(), T[:, -3:, 3].max())
    if e > .5 and T[-3:, :, 3].max() + T[:, :3, 3].max() + T[:, -3:, 3].max() > .5: print('  UYARI: yaprak yuvanin kenarinda kesiliyor, boy ya da dali kucult')
    return T
def cam_karti(tohum, renk=(c(46, 94, 72), c(126, 172, 98)), n=26):
    """Sivri ibre tutamlari: dibi genis, ucu sivri tuy."""
    rng = np.random.default_rng(tohum); T = tuval(); cizgi(T, (.5, .0), (.5, .92), .016, c(88, 66, 48))
    for i in range(n):
        f = i / (n - 1); y = .02 + .86 * f; L = (.47 * (1 - .72 * f ** 1.3)) * rng.uniform(.86, 1.06) * (.8 + .2 * S(f, 0, .12))
        for s in (-1, 1): k = .72 + .34 * f + rng.uniform(-.07, .07); yaprak_ciz(T, (.5, y), s * (66 - 34 * f + rng.uniform(-5, 5)), L, .070 * (1 - .35 * f), (renk[0] * k, renk[1] * k), egri=-s * .14, a=.45, b=.55, sade=True, golge=.35)
    yaprak_ciz(T, (.5, .84), 0, .15, .05, (renk[0] * 1.05, renk[1] * 1.05), sade=True); return kucult(T)
def egrelti_karti(tohum=5, renk=(c(58, 112, 56), c(150, 192, 88)), oran=.42, n=19):
    rng = np.random.default_rng(tohum); T = tuval(); cizgi(T, (.5, 0), (.5, .97), .008, c(120, 132, 66), oran)
    for i in range(n):
        f = i / (n - 1); y = .07 + .86 * f; L = .205 * S(f, -.25, .22) * (1 - f) ** .62 + .016
        for s in (-1, 1): k = .80 + .24 * f + rng.uniform(-.05, .05); yaprak_ciz(T, (.5, y + s * .008), s * (76 - 34 * f), L, .043 * (1 - .45 * f), (renk[0] * k, renk[1] * k), oran, egri=-s * .10, a=.35, b=.5, sade=True, golge=.35)
    yaprak_ciz(T, (.5, .92), 0, .075, .03, (renk[1] * .95, renk[1]), oran, sade=True); return kucult(T)
# mevsim: atlas(klasor, **SONBAHAR). yaprak: 4 yuvanin (dip, uc) rengi, ic: tac icindeki seridin (dip, uc) rengi, renk: PALET'in uzerine yazilir
SONBAHAR = dict(yaprak=[((150, 52, 26), (238, 134, 48)), ((126, 30, 28), (218, 74, 44)), ((132, 34, 36), (206, 66, 52)), ((158, 84, 30), (240, 178, 62))], ic=((92, 34, 24), (168, 74, 34)), renk=dict(cimen=((102, 100, 50), (164, 152, 82)), sap=((92, 98, 46), (140, 146, 66)), sari=((222, 120, 30), (255, 206, 84))))
def palet_karti(px=512, ic=((44, 84, 48), (92, 134, 62))):
    T = np.ones((px, px, 4), np.float32); y = S((np.arange(px) + .5) / px * 4, .02, .98)[:, None]; w = px // 16
    for i, (a, b) in enumerate(PALET.values()): T[:, i * w:(i + 1) * w, :3] = (c(*a) + (c(*b) - c(*a)) * y)[:, None]
    n = px // 2; Y, X = np.meshgrid((np.arange(n) + .5) / n, (np.arange(px) + .5) / px, indexing='ij'); k = np.abs(Y - .5) * 2; r = c(44, 96, 72) + (c(108, 164, 98) - c(44, 96, 72)) * (S(X, 0, 1) * .55 + .35 * k)[..., None]; dm = np.abs(((X * .9 - .32 * k ** 1.6) * 9) % 1 - .5); r = r * (1 - .13 * S(dm, .20, .0))[..., None] * (1 + .10 * np.where(Y > .5, 1, -1) * S(k, .02, .1))[..., None]
    e = S(k + .05 * np.sin(X * 23) + .04 * np.sin(X * 51), .70, .84)[..., None]; r = r * (1 - e) + (c(196, 206, 124) * (.86 + .2 * X[..., None])) * e; r = r + (c(170, 200, 124) - r) * (S(k, .07 * (1.1 - X), .015) * .8)[..., None]; T[n:, :, :3] = r
    rng = np.random.default_rng(5); K = tuval(px); K[...] = (*(c(*ic[0]) * .68), 1)                                                            # sik koyu yaprak seridi (v .25-.50): ic hacim
    for f in np.linspace(0, 1, 230): b = rng.uniform(.10, .135); k = .62 + .42 * f; yaprak_ciz(K, (rng.uniform(-.05, 1.05), rng.uniform(.14, .56)), rng.uniform(-180, 180), b, b * .6, (c(*ic[0]) * k, c(*ic[1]) * k), rng=rng)
    T[px // 4:n] = kucult(K)[px // 4:n]; return T
def kaydet(A, yol, veri=False):
    import bpy; h, w = A.shape[:2]; im = bpy.data.images.new(os.path.basename(yol), w, h, alpha=A.shape[2] == 4)
    if A.shape[2] == 3: A = np.dstack([A, np.ones((h, w))])
    if veri: im.colorspace_settings.name = 'Non-Color'
    im.pixels.foreach_set(np.clip(A, 0, 1).astype(np.float32).ravel()); im.filepath_raw = yol; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im); print('doku', yol)
def atlas(klasor, ad='bitki_atlas', yaprak=None, ic=None, renk=None, cam=None, ozel=None):
    """yaprak: tek (dip, uc) ya da 4 tane; ic: tac ici serit; renk: PALET degisiklikleri; cam: igne yaprak (dip, uc). Hepsi sRGB 0-255. Verilmezse yesil.
    ozel: {yuva adi: kart} kendi kartin, o yuvadaki hazir kartin yerine gecer (adlar YUVA'da; 'palet' haric).
    own card: replaces the default card of that slot. kart = 512x512x4 float RGBA 0-1, row 0 = bottom:
    T = tuval(); yaprak_ciz(T, ...); cizgi(T, ...); ozel={'egrelti': kucult(T)}. The atlas has these 8 slots only."""
    PALET.update(renk or {}); Y = [yaprak] * 4 if yaprak and not isinstance(yaprak[0][0], (tuple, list)) else yaprak; ic = ic or (tuple(np.mean([y[0] for y in Y], 0) * .7), tuple(np.mean([y[1] for y in Y], 0) * .72)) if Y else ic
    P = {'yaprak%d' % i: yaprak_karti(11 + i, (18, 16, 20, 15)[i], **(dict(renk=(c(*Y[i][0]), c(*Y[i][1]))) if Y else {})) for i in range(4)}; CR = dict(renk=(c(*cam[0]), c(*cam[1]))) if cam else {}; P.update(cam0=cam_karti(3, **CR), cam1=cam_karti(8, n=22, **CR), egrelti=egrelti_karti(), palet=palet_karti(**(dict(ic=ic) if ic else {}))); A = np.zeros((1024, 2048, 4), np.float32)
    for k, t in (ozel or {}).items():
        if k not in YUVA or k == 'palet' or np.shape(t) != (512, 512, 4): raise ValueError('ozel: yuva adi %s ya da kart boyu yanlis (512x512x4; palet degismez)' % k)
        P[k] = t
    for k, (x, y) in YUVA.items():
        t = P[k]
        if k != 'palet': t = tasir(t); print('  %s doluluk %.2f' % (k, (t[..., 3] > .5).mean()))
        A[y * 512:y * 512 + 512, x * 512:x * 512 + 512] = t
    os.makedirs(klasor, exist_ok=True); yol = os.path.join(klasor, ad + '.png'); kaydet(A, yol); return yol
# ---- kabuk ----
def gurultu(n, m, fx, fy, tohum):
    """Dosenen yumusak gurultu, 0-1. n satir, m sutun."""
    R = np.random.default_rng(tohum).random((fy, fx)); y = np.arange(n) / n * fy; x = np.arange(m) / m * fx; i, j = y.astype(int), x.astype(int); a, b = (S(v % 1, 0, 1) for v in (y, x)); I, J = np.ix_(i, j); g = lambda p, q: R[(I + p) % fy, (J + q) % fx]; a, b = a[:, None], b[None]
    return (g(0, 0) * (1 - b) + g(0, 1) * b) * (1 - a) + (g(1, 0) * (1 - b) + g(1, 1) * b) * a
KABUK = {'mese': dict(hx=7, hy=4, renk=((92, 72, 60), (138, 110, 88), (170, 142, 114)), carp=.035, lif=.35, derin=1.), 'cam': dict(hx=6, hy=9, renk=((92, 62, 52), (142, 98, 76), (176, 130, 100)), carp=.02, lif=.2, derin=1.), 'kuru': dict(hx=9, hy=2, renk=((92, 86, 82), (138, 130, 120), (178, 170, 156)), carp=.05, lif=.8, derin=.8)}
def kabuk(klasor, tur='mese', n=1024, m=512, tohum=4):
    """Iri kabuk plakalari (uzun Voronoi hucresi). Renk + normal (OpenGL, yesil yukari). U cevre, V boy; gercek olcude V = 2U."""
    p = KABUK[tur]; rng = np.random.default_rng(tohum); Y, X = np.meshgrid((np.arange(n) + .5) / n, (np.arange(m) + .5) / m, indexing='ij')
    X = X + p['carp'] * (gurultu(n, m, 3, 6, 1) - .5) * 2 + p['carp'] * .5 * (gurultu(n, m, 8, 20, 2) - .5); Yw = Y + .03 * (gurultu(n, m, 6, 6, 3) - .5); hx, hy = p['hx'], p['hy']; J = rng.uniform(.12, .88, (hy, hx, 2)); D = rng.random((hy, hx)); gx, gy = X * hx, Yw * hy; ix, iy = np.floor(gx).astype(int), np.floor(gy).astype(int); f1 = np.full(X.shape, 9.); f2 = f1.copy(); kim = np.zeros(X.shape); yk = np.zeros(X.shape)
    for a in (-1, 0, 1):
        for b in (-2, -1, 0, 1, 2):
            kx, ky = ix + b, iy + a; j = J[ky % hy, kx % hx]; dx = gx - (kx + j[..., 0]); dy = (gy - (ky + j[..., 1])); d = np.abs(dx) ** 1.6 + np.abs(dy * 1.05) ** 1.6 * .55; k = d < f1; f2 = np.where(k, f1, np.minimum(f2, d)); kim = np.where(k, D[ky % hy, kx % hx], kim); yk = np.where(k, dy, yk); f1 = np.where(k, d, f1)
    e = f2 - f1; ey, ex = np.gradient(e, 2. / n, 1. / m); e = e / np.maximum(np.hypot(ex, ey), .5 * hx) * hx; H = S(e, .0, .17); lif = gurultu(n, m, 40, 7, 5) * .6 + gurultu(n, m, 90, 10, 6) * .4; H = H * (.80 + .2 * kim) + p['lif'] * .30 * (lif - .5) * H; R = [c(*x) for x in p['renk']]
    k = S(H, .0, .55)[..., None]; r = R[0] * (1 - k) + R[1] * k; u = np.clip(S(H, .62, 1.) * (.30 + .7 * kim) + .25 * S(yk, .0, .45) * k[..., 0], 0, 1)[..., None]; r = r * (1 - u) + R[2] * u; r *= (1 + .16 * (lif - .5) * (.5 + p['lif']))[..., None]; r *= (.92 + .16 * gurultu(n, m, 2, 3, 9))[..., None]
    z = H * .030 * p['derin']; gx = (np.roll(z, -1, 1) - np.roll(z, 1, 1)) * m / 2; gy = (np.roll(z, -1, 0) - np.roll(z, 1, 0)) * n / 2 / 2; N = np.dstack([-gx, -gy, np.ones_like(gx)]); N /= np.linalg.norm(N, axis=2)[..., None]; os.makedirs(klasor, exist_ok=True)
    kaydet(r, os.path.join(klasor, 'kabuk_%s.png' % tur)); kaydet(N * .5 + .5, os.path.join(klasor, 'kabuk_%s_normal.png' % tur), True)
if __name__ == '__main__':
    import sys; k = sys.argv[-1]; atlas(k); [kabuk(k, t) for t in KABUK]
